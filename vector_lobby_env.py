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

    def __init__(self, env_fns, *, batch_manager=None):
        self.envs = [make_env() for make_env in env_fns]
        self.num_envs = len(self.envs)
        self._requires_full_reset = False
        self._batch_manager = batch_manager
        self._last_native_batch = None
        self._native_array_batch_active = False

        if self.num_envs == 0:
            raise ValueError("É necessário criar pelo menos uma lobby.")

    def _validate_native_batch(self, native_batch):
        """Validate the single native batch without rebuilding a list of lobby dicts."""
        contract_id = getattr(native_batch, "contract_id", None)
        if contract_id is None:
            # Keep Python fixture managers usable; production C++ always returns v1.
            return False
        if contract_id != "tft.native-decision-batch":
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
        if not observations.flags.c_contiguous or not masks.flags.c_contiguous:
            raise RuntimeError("Buffers numericos do NativeDecisionBatch devem ser contiguos.")
        return True

    def _invalidate_all_wrapper_snapshots(self):
        for env in self.envs:
            invalidate = getattr(env, "_invalidate_current_snapshot", None)
            if callable(invalidate):
                invalidate()

    def reset(self, seed=None, *, return_observations=True):
        """Reset every lobby; optionally skip materializing the Python observation carrier."""
        observations = []
        try:
            if self._batch_manager is not None:
                if seed is not None and (
                    isinstance(seed, bool)
                    or not isinstance(seed, (int, np.integer))
                    or not 0 <= int(seed) <= 0xFFFFFFFF
                    or int(seed) + self.num_envs - 1 > 0xFFFFFFFF
                ):
                    raise ValueError("seed e offsets por lobby devem caber em uint32.")
                native_batch = self._batch_manager.reset(seed=seed)
                self._last_native_batch = native_batch
                if self._validate_native_batch(native_batch):
                    # Keep the aggregate observation/mask carriers as the
                    # production path. Populate only the wrapper's reset-boundary
                    # compatibility handles; PPO consumes the aggregate batch.
                    for index, env in enumerate(self.envs):
                        env._consume_reset_result(
                            native_batch.lobby_result(index),
                            build_identity_envelopes=False,
                            return_observations=return_observations,
                        )
                    observations = []
                else:
                    if len(native_batch) != self.num_envs:
                        raise RuntimeError("LobbyBatchManager retornou quantidade incorreta de resets.")
                    observations = [
                        env._consume_reset_result(result, return_observations=return_observations)
                        for env, result in zip(self.envs, native_batch)
                    ]
            else:
                for lobby_index, env in enumerate(self.envs):
                    if seed is None:
                        if return_observations:
                            observations.append(env.reset())
                        else:
                            env.reset(return_observations=False)
                    else:
                        if (
                            isinstance(seed, bool)
                            or not isinstance(seed, (int, np.integer))
                            or not 0 <= int(seed) <= 0xFFFFFFFF
                            or int(seed) + self.num_envs - 1 > 0xFFFFFFFF
                        ):
                            raise ValueError("seed e offsets por lobby devem caber em uint32.")
                        if return_observations:
                            observations.append(env.reset(seed=int(seed) + lobby_index))
                        else:
                            env.reset(seed=int(seed) + lobby_index, return_observations=False)
        except Exception:
            # A partial reset cannot restore a known vector boundary. Clear
            # every wrapper, including those not reached by the failing loop.
            self._invalidate_all_wrapper_snapshots()
            self._requires_full_reset = True
            raise

        if not return_observations:
            stacked_observations = None
        elif self._last_native_batch is not None and self._validate_native_batch(self._last_native_batch):
            # Borrow the native aggregate carrier; no per-lobby stack is created.
            stacked_observations = np.asarray(self._last_native_batch.observations)
        else:
            try:
                stacked_observations = np.stack(observations).astype(np.float32, copy=False)
            except Exception:
                self._requires_full_reset = True
                raise

        self._requires_full_reset = False
        self._native_array_batch_active = False
        return stacked_observations

    def get_packed_action_masks_batch(self):
        """Borrow the aggregate [lobby, player, packed-mask] buffer when revisions match."""
        batch = self._last_native_batch
        if (
            batch is not None
            and self._validate_native_batch(batch)
            and os.environ.get("TFT_ABLATE_ITEM_ACTIONS") != "1"
        ):
            # A terminal lobby is reset by the Python lifecycle adapter after
            # the step batch was produced. In that case its current masks no
            # longer belong to this batch, so use the wrapper-owned current rows.
            lobby_done = np.asarray(batch.lobby_done, dtype=np.bool_)
            current = np.asarray(batch.action_masks)
            if batch.kind == "reset" or not bool(lobby_done.any()):
                return current

            # Only terminal lobbies crossed an auto-reset boundary. Keep the
            # nonterminal rows as native views and replace reset rows locally.
            merged = np.array(current, copy=True)
            for lobby_index in np.flatnonzero(lobby_done):
                merged[int(lobby_index)] = self.envs[
                    int(lobby_index)
                ].get_packed_action_masks_for_training()
            return merged

        # Compatibility and item-action ablation path for wrapper-only adapters.
        return np.stack([
            env.get_packed_action_masks_for_training()
            for env in self.envs
        ]).astype(np.bool_, copy=False)

    def semantic_projection_supported(self):
        """Whether the native manager can project any pinned snapshot, including auto-reset rows."""
        return (
            self._batch_manager is not None
            and callable(getattr(self._batch_manager, "semantic_projection_from_snapshots", None))
        )

    def semantic_projection_from_snapshots(self, lobby_snapshots, catalog_map, contract_hash):
        """Project a set of independently pinned lobby snapshots in one C++ call."""
        if not self.semantic_projection_supported():
            return None
        return self._batch_manager.semantic_projection_from_snapshots(
            lobby_snapshots, catalog_map, contract_hash
        )

    def semantic_projection_available(self):
        """Whether the latest vector snapshot is owned by a projectable native batch."""
        batch = self._last_native_batch
        if batch is None or not callable(getattr(batch, "semantic_projection", None)):
            return False
        return not (batch.kind == "step" and bool(np.asarray(batch.lobby_done).any()))

    def semantic_projection(self, catalog_map, contract_hash):
        """Project the latest immutable native batch without rebuilding Python player rows."""
        batch = self._last_native_batch
        if not self.semantic_projection_available():
            return None
        return batch.semantic_projection(catalog_map, contract_hash)

    def native_ppo_input(self, catalog_map, contract_hash):
        """Return one aggregate policy/context payload when the native revision is current."""
        batch = self._last_native_batch
        producer = getattr(batch, "ppo_input", None) if batch is not None else None
        if not callable(producer) or os.environ.get("TFT_ABLATE_ITEM_ACTIONS") == "1":
            return None
        if batch.kind == "step" and bool(np.asarray(batch.lobby_done).any()):
            # Auto-reset rows have a different snapshot identity from this step batch.
            return None
        # Native array steps advance the C++ batch owner directly; the
        # per-lobby Python wrappers are intentionally not synchronized on this
        # hot path. Their cached mask views therefore cannot be used to decide
        # whether the aggregate native snapshot is current. Reset and terminal
        # auto-reset boundaries are handled by the batch kind/lobby_done checks
        # above, which are authoritative for this transport.
        return producer(catalog_map, contract_hash)

    def supports_native_action_batch(self):
        """Whether the vector can submit one contiguous action carrier to C++."""
        return (
            self._batch_manager is not None
            and callable(getattr(self._batch_manager, "step_array", None))
        )

    def get_terminal_results_batch(self):
        """Borrow normalized terminal facts from the native StepResult batch."""
        batch = self._last_native_batch
        if batch is None or getattr(batch, "kind", None) != "step":
            return None
        placements = np.asarray(batch.terminal_placements)
        ranking = np.asarray(batch.terminal_ranking)
        rounds = np.asarray(batch.terminal_rounds)
        expected = (len(self.envs), self.PLAYERS_PER_LOBBY)
        if placements.shape != expected or ranking.shape != expected or rounds.shape != (len(self.envs),):
            raise RuntimeError("Native terminal-result carriers are misaligned with the vector batch.")
        if placements.dtype != np.int32 or ranking.dtype != np.int32 or rounds.dtype != np.int32:
            raise TypeError("Native terminal-result carriers must use int32.")
        return placements, ranking, rounds

    def get_lobby_done_batch(self, infos=None):
        """Expose one lobby-done flag per row from the native step carrier."""
        batch = self._last_native_batch
        if batch is not None:
            values = np.asarray(batch.lobby_done)
            if values.dtype != np.bool_ or values.shape != (len(self.envs),):
                raise RuntimeError("Native lobby-done carrier is misaligned with the vector batch.")
            return values
        if infos is None or len(infos) != len(self.envs):
            raise ValueError("Per-lobby infos are required when no native batch is available.")
        return np.fromiter(
            (bool(info.get("lobby_done", False)) for info in infos),
            dtype=np.bool_,
            count=len(infos),
        )

    def get_anti_loop_metrics(self):
        """Return lobby-wide anti-loop counters through one native batch call."""
        native_getter = getattr(self._batch_manager, "anti_loop_metrics", None)
        if callable(native_getter):
            return dict(native_getter())

        # Lightweight test/oracle adapters have no aggregate native manager.
        # Production uses the single C++ aggregation above.
        totals = {}
        for env in self.envs:
            getter = getattr(env, "get_anti_loop_metrics", None)
            if not callable(getter):
                continue
            for key, value in getter().items():
                totals[key] = totals.get(key, 0) + value
        return totals

    def env_method(self, method_name, *args, **kwargs):
        """Mantém compatibilidade com as chamadas do Trainer."""
        return [
            getattr(env, method_name)(*args, **kwargs)
            for env in self.envs
        ]

    def get_snapshot_metadata(self):
        """Retorna a identidade do snapshot atualmente exposto por cada lobby."""
        snapshots = []
        for env in self.envs:
            getter = getattr(env, "get_snapshot_metadata", None)
            snapshots.append(dict(getter()) if callable(getter) else None)
        return snapshots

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

        if isinstance(actions, np.ndarray) and self.supports_native_action_batch():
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

                native_batch = self._batch_manager.step_array(actions)
                self._last_native_batch = native_batch
                if not self._validate_native_batch(native_batch):
                    raise RuntimeError("NativeDecisionBatch returned an invalid step carrier.")

                rewards = np.asarray(native_batch.rewards, dtype=np.float32)
                dones = np.asarray(native_batch.dones, dtype=np.bool_)
                lobby_done = np.asarray(native_batch.lobby_done, dtype=np.bool_)
                terminal_reset = bool(lobby_done.any())
                # The PPO hot path consumes typed native carriers directly.
                # Materialize per-lobby Python info mappings only for public
                # callers or terminal boundaries that require reset evidence.
                infos = (
                    list(native_batch.lobby_results)
                    if return_infos or terminal_reset else []
                )
                observations = (
                    np.asarray(native_batch.observations, dtype=np.float32)
                    if return_observations or terminal_reset else None
                )

                if terminal_reset:
                    # Only auto-reset boundaries require Python snapshot wrapping.
                    observations = np.array(observations, copy=True)
                    dones = np.array(dones, copy=True)
                    for lobby_index, info in enumerate(infos):
                        env = self.envs[lobby_index]
                        step_snapshot = type(env)._copy_snapshot_metadata(
                            info["decision_snapshot"]
                        )
                        info["decision_snapshot"] = step_snapshot
                        if lobby_done[lobby_index]:
                            info["lobby_done"] = True
                            info["finished"] = True
                            info["step_result_snapshot"] = step_snapshot
                            info["terminal_snapshot"] = step_snapshot
                            info["final_state"] = {
                                "players": info.get("players", []),
                                "round": info.get("round"),
                                "stage": info.get("stage"),
                            }
                            observations[lobby_index] = env.reset()
                            reset_snapshot = env.get_snapshot_metadata()
                            info["next_snapshot"] = reset_snapshot
                            info["reset_info"] = {
                                "decision_snapshot": reset_snapshot,
                            }
                            dones[lobby_index, :] = True
                        else:
                            info["next_snapshot"] = step_snapshot

                self._requires_full_reset = False
                self._native_array_batch_active = True
                return observations, rewards, dones, infos
            except Exception:
                self._requires_full_reset = True
                self._invalidate_all_wrapper_snapshots()
                raise

        # Explicit list/dict actions are a compatibility oracle. Once the
        # native array path has advanced an episode, do not reuse stale wrappers.
        if self._native_array_batch_active:
            raise RuntimeError(
                "Native action-batch mode is active; submit contiguous [lobby, 8, 6] arrays "
                "or reset the vector before using list/dict compatibility actions."
            )
        if (
            self._batch_manager is not None
            and not isinstance(actions, np.ndarray)
            and self._last_native_batch is not None
            and self._last_native_batch.kind == "reset"
        ):
            for index, env in enumerate(self.envs):
                env._consume_reset_result(self._last_native_batch.lobby_result(index))

        try:
            all_obs = []
            all_rewards = []
            all_dones = []
            all_infos = []
            native_batch_aligned = False

            if self._batch_manager is not None:
                # The contiguous array transport is handled by the native
                # fast path above. This branch is only the legacy list/dict
                # adapter for managers without that transport.
                if isinstance(actions, np.ndarray):
                    actions = [lobby.tolist() for lobby in actions]
                prepared = [
                    env._prepare_batch_step(lobby_actions)
                    for env, lobby_actions in zip(self.envs, actions)
                ]
                source_snapshots = [entry[1] for entry in prepared]
                native_batch = self._batch_manager.step([entry[0] for entry in prepared])
                self._last_native_batch = native_batch
                native_batch_aligned = self._validate_native_batch(native_batch)
                if native_batch_aligned:
                    step_results = [
                        env._consume_step_result(
                            native_batch.lobby_result(index), source_snapshots[index]
                        )
                        for index, env in enumerate(self.envs)
                    ]
                else:
                    if len(native_batch) != self.num_envs:
                        raise RuntimeError("LobbyBatchManager retornou quantidade incorreta de steps.")
                    step_results = [
                        env._consume_step_result(result, source_snapshots[index])
                        for index, (env, result) in enumerate(zip(self.envs, native_batch))
                    ]
            else:
                # The wrapper path owns a new per-lobby transition. Any previous
                # aggregate carrier (typically the reset batch) is no longer the
                # current snapshot and must not be exposed to native PPO consumers.
                self._last_native_batch = None
                step_results = [
                    env.step(lobby_actions)
                    for env, lobby_actions in zip(self.envs, actions)
                ]

            materialize_rows = not native_batch_aligned or (
                self._last_native_batch is not None
                and bool(np.asarray(self._last_native_batch.lobby_done).any())
            )
            for lobby_index, (env, (obs, rewards, lobby_done, info)) in enumerate(
                zip(self.envs, step_results)
            ):
                rewards = np.asarray(rewards, dtype=np.float32)
                if rewards.shape != (self.PLAYERS_PER_LOBBY,):
                    raise ValueError(
                        f"Shape de rewards inválido: {rewards.shape}"
                    )

                if self._batch_manager is not None and native_batch_aligned:
                    dones = np.asarray(
                        self._last_native_batch.dones[lobby_index], dtype=np.bool_
                    )
                else:
                    dones = np.asarray(
                        [not player.alive for player in env.players],
                        dtype=np.bool_,
                    )
                if lobby_done:
                    dones = np.ones(self.PLAYERS_PER_LOBBY, dtype=np.bool_)

                info = dict(info)
                info["lobby_done"] = bool(lobby_done)

                # Este é o snapshot produzido pelo step: rewards/dones pertencem
                # a esta transição, mesmo quando a lobby termina.
                step_result_snapshot = info.get("decision_snapshot")
                if step_result_snapshot is not None:
                    step_result_snapshot = dict(step_result_snapshot)
                info["step_result_snapshot"] = step_result_snapshot

                if lobby_done:
                    # StepResult already owns the final PlayerInfo placements
                    # and round. Do not query PublicState after the transition:
                    # that would re-read mutable Engine state after auto-reset.
                    info["final_state"] = {
                        "players": info.get("players", []),
                        "round": info.get("round"),
                        "stage": info.get("stage"),
                    }

                obs = np.asarray(obs, dtype=np.float32)

                if lobby_done:
                    # O reset muda a identidade/episódio da observação retornada.
                    # Nunca sobrescrever step_result_snapshot com essa identidade.
                    obs = env.reset()
                    getter = getattr(env, "get_snapshot_metadata", None)
                    next_snapshot = dict(getter()) if callable(getter) else None
                else:
                    next_snapshot = (
                        dict(step_result_snapshot)
                        if step_result_snapshot is not None
                        else None
                    )

                info["next_snapshot"] = next_snapshot

                if materialize_rows:
                    all_obs.append(obs)
                    all_rewards.append(rewards)
                    all_dones.append(dones)
                all_infos.append(info)

            native_batch = self._last_native_batch
            if native_batch_aligned and not materialize_rows:
                # No lobby crossed an auto-reset boundary: observations,
                # rewards and dones are already aligned contiguous batch views.
                # Keep the native owner alive through self._last_native_batch.
                return (
                    np.asarray(native_batch.observations),
                    np.asarray(native_batch.rewards),
                    np.asarray(native_batch.dones),
                    all_infos,
                )

            # A terminal lobby has a new reset observation/mask identity. The
            # mixed result must therefore be materialized from current wrappers.
            return (
                np.stack(all_obs).astype(np.float32, copy=False),
                np.stack(all_rewards).astype(np.float32, copy=False),
                np.stack(all_dones).astype(np.bool_, copy=False),
                all_infos,
            )

        except Exception as exc:
            # The failing env.step may itself have advanced before raising.
            # Clear every wrapper so no stale or partially published snapshot
            # remains observable while the vector is in its recovery state.
            self._invalidate_all_wrapper_snapshots()
            self._requires_full_reset = True
            raise RuntimeError(
                "LobbyVectorEnv interrompido durante step; o estado das lobbies "
                "pode estar dessincronizado. Chame reset() completo antes de continuar."
            ) from exc

    def close(self):
        if self._batch_manager is not None:
            self._batch_manager.close()
            return
        for env in self.envs:
            close_method = getattr(env, "close", None)
            if callable(close_method):
                close_method()