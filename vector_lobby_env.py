import os

import numpy as np

from engine_contracts import PLAYERS_PER_LOBBY


class LobbyVectorEnv:
    """
    Adaptador vetorizado para TFTLobby.

    Cada ambiente representa uma lobby com 8 jogadores.
    Não cria uma policy por jogador: o Trainer continua
    compartilhando a mesma TFTPolicy entre todos.
    """


    PLAYERS_PER_LOBBY = PLAYERS_PER_LOBBY

    def __init__(self, env_fns, *, batch_manager=None, capture_audit_snapshot=True):
        self.envs = [make_env() for make_env in env_fns]
        self.num_envs = len(self.envs)
        self._requires_full_reset = False
        if self.num_envs == 0:
            raise ValueError("É necessário criar pelo menos uma lobby.")
        if batch_manager is None:
            raise ValueError("LobbyVectorEnv requires the native LobbyBatchManager.")
        self._batch_manager = batch_manager
        self._capture_audit_snapshot = bool(capture_audit_snapshot)
        self._last_native_batch = None

    def _validate_native_batch(self, native_batch):
        """Validate the single native batch without rebuilding a list of lobby dicts."""
        contract_id = native_batch.contract_id
        if contract_id not in ("tft.native-decision-batch", "tft.native-auto-reset-batch"):
            raise RuntimeError(f"Contrato nativo desconhecido: {contract_id!r}")
        if int(native_batch.contract_version) != 1:
            raise RuntimeError(
                f"Versao NativeDecisionBatch nao suportada: {native_batch.contract_version}"
            )
        if int(native_batch.lobby_count) != self.num_envs:
            raise RuntimeError("NativeDecisionBatch retornou quantidade incorreta de lobbies.")
        observations = np.asarray(native_batch.observations)
        masks = np.asarray(native_batch.action_masks)
        if observations.ndim != 3 or observations.shape[:2] != (self.num_envs, self.PLAYERS_PER_LOBBY):
            raise RuntimeError(f"Shape de observations do NativeDecisionBatch invalido: {observations.shape}")
        if masks.ndim != 3 or masks.shape[:2] != (self.num_envs, self.PLAYERS_PER_LOBBY):
            raise RuntimeError(f"Shape de action_masks do NativeDecisionBatch invalido: {masks.shape}")
        if observations.dtype != np.float32 or masks.dtype != np.bool_:
            raise TypeError("NativeDecisionBatch observations/masks must preserve float32/bool dtypes.")
        if not observations.flags.c_contiguous or not masks.flags.c_contiguous:
            raise RuntimeError("Buffers numericos do NativeDecisionBatch devem ser contiguos.")
        if native_batch.kind == "step":
            rewards = np.asarray(native_batch.rewards)
            dones = np.asarray(native_batch.dones)
            expected = (self.num_envs, self.PLAYERS_PER_LOBBY)
            if rewards.dtype != np.float32 or rewards.shape != expected:
                raise TypeError("Native StepResult rewards must be float32 [lobby, player].")
            if dones.dtype != np.bool_ or dones.shape != expected:
                raise TypeError("Native StepResult dones must be bool [lobby, player].")
            if not rewards.flags.c_contiguous or not dones.flags.c_contiguous:
                raise RuntimeError("Native StepResult reward/done carriers must be contiguous.")
        return True

    def _invalidate_all_wrapper_snapshots(self):
        for env in self.envs:
            env._invalidate_current_snapshot()

    def reset(self, seed=None, *, return_observations=True):
        """Reset all native Engines and borrow the aggregate observation carrier."""
        if seed is not None and (
            isinstance(seed, bool)
            or not isinstance(seed, (int, np.integer))
            or not 0 <= int(seed) <= 0xFFFFFFFF
            or int(seed) + self.num_envs - 1 > 0xFFFFFFFF
        ):
            raise ValueError("seed e offsets por lobby devem caber em uint32.")
        try:
            native_batch = self._batch_manager.reset(
                seed=seed,
                capture_audit_snapshot=self._capture_audit_snapshot,
            )
            if not self._validate_native_batch(native_batch):
                raise RuntimeError("LobbyBatchManager retornou um NativeDecisionBatch invalido.")
            self._last_native_batch = native_batch
            # The Trainer consumes the aggregate native carrier directly.
            # Do not expand per-lobby wrapper snapshots on its hot reset path;
            if return_observations and self._capture_audit_snapshot:
                for index, env in enumerate(self.envs):
                    env._consume_reset_result(
                        native_batch.lobby_result(index),
                        build_identity_envelopes=False,
                        return_observations=True,
                    )
            else:
                self._invalidate_all_wrapper_snapshots()
        except Exception:
            self._last_native_batch = None
            self._invalidate_all_wrapper_snapshots()
            self._requires_full_reset = True
            raise

        self._requires_full_reset = False
        if not return_observations:
            return None
        return np.asarray(native_batch.observations)

    def get_packed_action_masks_batch(self):
        """Borrow the native packed masks for the aligned next decision state."""
        batch = self._last_native_batch
        if batch is None or not self._validate_native_batch(batch):
            raise RuntimeError("Packed action masks require the current NativeDecisionBatch.")
        packed = np.asarray(batch.action_masks)

        if os.environ.get("TFT_ABLATE_ITEM_ACTIONS") == "1":
            # Apply the explicit item-action ablation to the aggregate carrier.
            # The only special case is a mandatory anvil choice (type 7).
            packed = np.array(packed, copy=True)
            type_masks = packed[..., :9]
            legal_counts = type_masks.sum(axis=-1)
            mandatory_anvil = (legal_counts == 1) & type_masks[..., 7]
            type_masks[..., 7] &= mandatory_anvil
            type_masks[..., 8] = False
            if not type_masks.any(axis=-1).all():
                raise RuntimeError(
                    "A ablação de ações de item removeu todas as ações legais "
                    "de um snapshot nativo; nenhuma ação substituta será inventada."
                )

        packed.flags.writeable = False
        return packed

    def native_ppo_input(self, catalog):
        """Return PPO carriers using the Trainer-owned immutable native catalog."""
        if catalog is None:
            raise ValueError("Native semantic catalog owner is required for PPO projection.")
        batch = self._last_native_batch
        if batch is None:
            raise RuntimeError("Native PPO input requires the current native batch.")
        # NativeAutoResetBatch keeps transition provenance and next-state
        # identity in separate native owners, including mixed terminal rows.
        payload = batch.ppo_input(catalog)
        if os.environ.get("TFT_ABLATE_ITEM_ACTIONS") == "1":
            # Preserve native contexts and semantic projection; replace only
            # the packed legality carrier with the explicit ablation view.
            payload["action_masks"] = self.get_packed_action_masks_batch()
        return payload

    def get_terminal_lobby_snapshot(self, lobby_index):
        """Return only terminal identity, player facts and the native audit snapshot."""
        if not self._capture_audit_snapshot:
            raise RuntimeError(
                "Terminal audit snapshots require capture_audit_snapshot=True."
            )
        batch = self._last_native_batch
        if batch is None or batch.kind != "step":
            raise RuntimeError("Terminal lobby snapshots require the current StepResult batch.")
        if (
            isinstance(lobby_index, bool)
            or not isinstance(lobby_index, (int, np.integer))
            or not 0 <= int(lobby_index) < self.num_envs
        ):
            raise IndexError("terminal lobby index is outside the current native batch.")
        index = int(lobby_index)
        lobby_done = np.asarray(batch.lobby_done)
        if lobby_done.shape != (self.num_envs,) or lobby_done.dtype != np.bool_:
            raise RuntimeError("Native lobby-done carrier is misaligned with the vector batch.")
        if not bool(lobby_done[index]):
            raise RuntimeError("Requested lobby has no terminal StepResult.")
        return batch.terminal_snapshot(index)

    def get_terminal_results_batch(self):
        """Borrow normalized terminal facts from the native StepResult batch."""
        batch = self._last_native_batch
        if batch is None or batch.kind != "step":
            raise RuntimeError("Native terminal results require the current StepResult batch.")
        placements = np.asarray(batch.terminal_placements)
        ranking = np.asarray(batch.terminal_ranking)
        rounds = np.asarray(batch.terminal_rounds)
        expected = (len(self.envs), self.PLAYERS_PER_LOBBY)
        if placements.shape != expected or ranking.shape != expected or rounds.shape != (len(self.envs),):
            raise RuntimeError("Native terminal-result carriers are misaligned with the vector batch.")
        if placements.dtype != np.int32 or ranking.dtype != np.int32 or rounds.dtype != np.int32:
            raise TypeError("Native terminal-result carriers must use int32.")
        return placements, ranking, rounds

    def get_lobby_done_batch(self):
        """Expose one lobby-done flag per row from the native step carrier."""
        batch = self._last_native_batch
        if batch is not None:
            values = np.asarray(batch.lobby_done)
            if values.dtype != np.bool_ or values.shape != (len(self.envs),):
                raise RuntimeError("Native lobby-done carrier is misaligned with the vector batch.")
            return values
        raise RuntimeError("Native lobby-done carrier is unavailable; reset and step through LobbyBatchManager.")

    def get_anti_loop_metrics(self):
        """Return lobby-wide anti-loop counters through one native batch call."""
        return self._batch_manager.anti_loop_metrics()

    def step(self, actions, *, return_observations=True, return_infos=True):
        """
        Entrada:
            actions: [lobby][jogador]

        Saídas:
            observations: (lobbies, 8, obs_dim)
            rewards:      (lobbies, 8)
            dones:        (lobbies, 8)
            infos:        uma info por lobby

        Em auto-reset terminal, info mantém separados o snapshot que
        produziu reward/done e o snapshot da nova observação retornada.
        """
        if not self._capture_audit_snapshot and return_infos:
            raise ValueError(
                "return_infos=True requires capture_audit_snapshot=True."
            )
        if self._requires_full_reset:
            raise RuntimeError(
                "LobbyVectorEnv está em estado inconsistente após falha parcial; "
                "chame reset() em todas as lobbies antes de continuar."
            )

        if len(actions) != self.num_envs:
            raise ValueError(
                f"Recebi ações para {len(actions)} lobbies; "
                f"esperava {self.num_envs}."
            )

        if isinstance(actions, np.ndarray):
            try:
                expected_shape = (
                    self.num_envs,
                    self.PLAYERS_PER_LOBBY,
                    self.envs[0].ACTION_COMPONENTS,
                )
                if actions.shape != expected_shape or actions.dtype not in (np.int64, np.int32):
                    raise ValueError(
                        f"Native action batch must be int64/int32 {expected_shape}; "
                        f"received {actions.dtype} {actions.shape}."
                    )
                if not actions.flags.c_contiguous:
                    raise ValueError("Native action batch must be C-contiguous.")

                native_batch = self._batch_manager.step_array_autoreset(
                    actions,
                    capture_audit_snapshot=self._capture_audit_snapshot,
                )
                self._last_native_batch = native_batch
                if not self._validate_native_batch(native_batch):
                    raise RuntimeError("NativeDecisionBatch returned an invalid step carrier.")

                rewards = np.asarray(native_batch.rewards)
                dones = np.asarray(native_batch.dones)
                # NativeAutoResetBatch aligns next-state observations, masks
                # and contexts in C++. The Trainer hot path never materializes
                # per-lobby mappings or synchronizes wrapper snapshots.
                infos = list(native_batch.lobby_results) if return_infos else []
                observations = (
                    np.asarray(native_batch.observations, dtype=np.float32)
                    if return_observations else None
                )

                self._requires_full_reset = False
                return observations, rewards, dones, infos
            except Exception:
                self._last_native_batch = None
                self._requires_full_reset = True
                self._invalidate_all_wrapper_snapshots()
                raise

        if not isinstance(actions, np.ndarray):
            raise TypeError(
                "LobbyVectorEnv.step requires a contiguous native action array "
                "with shape [lobby, player, action_component]."
            )
    def close(self):
        self._batch_manager.close()
