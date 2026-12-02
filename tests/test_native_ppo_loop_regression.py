"""Integration regressions for native action masks and PPO strategy signals.

Champion identities are loaded from the active production catalog so these tests
remain valid when the TFT set changes.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import torch

from action_contract import MASK_SHAPES
from policy import TFTPolicy, ACTION_DIMS
from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager, _NativeSemanticCatalog
from vector_lobby_env import LobbyVectorEnv
from native_ppo_input import NativePPOInputBatch
from semantic_observation import build_semantic_state_checkpoint_contract, catalog_identity


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "data" / "units_gerado.json"


def _active_champion_ids(count: int = 2) -> list[str]:
    with CATALOG_PATH.open(encoding="utf-8") as source:
        catalog = json.load(source)
    ids = [
        str(unit.get("apiName", "")).strip()
        for unit in catalog
        if str(unit.get("apiName", "")).strip()
    ]
    # Preserve catalog order while avoiding duplicate identifiers.
    ids = list(dict.fromkeys(ids))
    if len(ids) < count:
        raise AssertionError(
            f"Active champion catalog needs at least {count} unique API IDs; got {len(ids)}"
        )
    return ids[:count]


def _state_signature(player):
    def slots(units):
        return tuple(
            (u.get("champion_id"), u.get("uuid"), int(u.get("star", 0)))
            if u.get("occupied") else None
            for u in units
        )
    return slots(player["board"]), slots(player["bench"])


def _move_action(source, target):
    # PPO action layout: type, shop, bench, board_target, board_source, move_target.
    return [4, 0, 0, target, source, target]


def test_native_mask_blocks_reverse_swap_and_executor_rejects_forced_reverse():
    first_champion, second_champion = _active_champion_ids(2)
    lobby = CppTFTLobbyWrapper(seed=20261022)
    try:
        lobby.reset(seed=20261022)
        native = lobby._engine

        assert native.set_player_economy_for_testing(0, 10, 3, 0)
        assert native.set_unit_for_testing(0, True, 3, first_champion, 1)
        assert native.set_unit_for_testing(0, True, 10, second_champion, 1)

        before = lobby.get_audit_snapshot()["players"][0]
        before_signature = _state_signature(before)
        # The test-only setters mutate native state outside reset/step, so no new
        # observation/mask snapshot exists yet. Read the native mask directly for
        # this fixture; production consumers must use the wrapper's correlated snapshot.
        forward_masks = native.get_action_masks()[0]
        assert bool(forward_masks["type_mask"][4])
        assert bool(forward_masks["board_move_target_masks"][3][10]), (
            "O movimento inicial deve ser elegível na máscara nativa."
        )

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = _move_action(3, 10)
        lobby.step(actions)

        after_forward = lobby.get_audit_snapshot()["players"][0]
        assert _state_signature(after_forward) != before_signature, (
            "A engine não aplicou o primeiro movimento autorizado; "
            f"before={before_signature!r}, after={_state_signature(after_forward)!r}"
        )

        reverse_masks = lobby.get_action_masks()[0]
        reverse_allowed = bool(reverse_masks["board_move_target_masks"][10][3])
        assert not reverse_allowed, (
            "A máscara C++ permitiu a reversão imediata 10->3. "
            f"mask[10][3]={int(reverse_masks['board_move_target_masks'][10][3])}; "
            f"board={_state_signature(after_forward)!r}"
        )

        # Bypass the policy mask to exercise the executor's second line of defense.
        before_forced_reverse = _state_signature(after_forward)
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = _move_action(10, 3)
        lobby.step(actions)
        after_forced_reverse = lobby.get_audit_snapshot()["players"][0]
        assert _state_signature(after_forced_reverse) == before_forced_reverse, (
            "A execução C++ aceitou uma reversão que a máscara deveria bloquear. "
            f"before={before_forced_reverse!r}, after={_state_signature(after_forced_reverse)!r}"
        )
    finally:
        lobby.close()


def test_native_composition_score_requires_a_published_active_composition():
    lobby = CppTFTLobbyWrapper(seed=20261023)
    try:
        lobby.reset(seed=20261023)
        native = lobby._engine
        player_state = native.get_audit_snapshot()["players"][0]["strategic_state"]
        champion_ids = player_state.get("active_unit_ids", [])
        api_by_id = {
            int(internal_id): api_name
            for api_name, internal_id in native.get_champion_id_map().items()
        }

        if not player_state.get("active_composition_valid", False):
            # No active composition means no authoritative unit-priority snapshot.
            # The compatibility score must stay unavailable rather than inventing
            # a score for an arbitrary first catalog entry.
            assert not champion_ids
            for champion_id in _active_champion_ids(1):
                scores = [
                    float(native.get_unit_comp_score(0, champion_id, star))
                    for star in (1, 2, 3)
                ]
                assert scores == [0.0, 0.0, 0.0], (
                    "O score de composição foi publicado sem composição ativa: "
                    f"{champion_id}={scores}"
                )
            return

        assert champion_ids, "Composição ativa publicada sem unidades-alvo."
        champion_id = api_by_id.get(int(champion_ids[0]))
        assert champion_id, (
            "Unidade da composição ativa não existe no mapa do catálogo nativo."
        )
        scores = [
            float(native.get_unit_comp_score(0, champion_id, star))
            for star in (1, 2, 3)
        ]
        assert all(np.isfinite(score) for score in scores), (
            f"Scores nativos não finitos para {champion_id}: {scores}"
        )
        assert scores[1] > scores[0] and scores[2] > scores[1], (
            f"O sinal estratégico não diferencia tiers para unidade-alvo "
            f"{champion_id}: 1★={scores[0]}, 2★={scores[1]}, 3★={scores[2]}"
        )
    finally:
        lobby.close()


def _run_native_ppo_identity_replay(
    seed: int, decisions: int = 40, monkeypatch=None,
    disable_legacy_strategy_projection: bool = False,
):
    torch.manual_seed(seed)
    if disable_legacy_strategy_projection:
        if monkeypatch is None:
            raise ValueError("monkeypatch is required to isolate legacy producer environment.")
        monkeypatch.setenv("TFT_DISABLE_LEGACY_STRATEGY_PROJECTION", "1")

    item_catalog = ROOT / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, seed, "", str(item_catalog))
    env = LobbyVectorEnv(
        [lambda: CppTFTLobbyWrapper(
            seed=seed,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(0),
        )],
        batch_manager=manager,
    )
    try:
        env.reset(seed=seed, return_observations=False)
        champion_id_map = env.envs[0].get_champion_id_map()
        semantic_contract = build_semantic_state_checkpoint_contract(champion_id_map)
        catalog_identity_data = catalog_identity(champion_id_map)
        native_catalog = _NativeSemanticCatalog(
            champion_id_map,
            catalog_identity_data["sha256"],
            semantic_contract["sha256"],
        )
        native_payload = env.native_ppo_input(native_catalog)
        assert native_payload is not None
        current_input = NativePPOInputBatch.from_native_payload(native_payload, torch.device("cpu"))
        policy = TFTPolicy(
            obs_dim=int(current_input.observations.shape[-1]),
            action_dims=list(ACTION_DIMS),
            hidden_size=32,
            semantic_vocab_size=catalog_identity(champion_id_map)["vocab_size"],
        ).eval()
        trace = []
        seen_rounds = set()

        for _ in range(decisions):
            ppo_input = current_input
            obs_tensor = ppo_input.observations
            masks = ppo_input.masks
            semantic_state = ppo_input.semantic_state
            identities = ppo_input.identities
            assert len(identities) == 8
            assert all(item["player_id"] == index for index, item in enumerate(identities))
            assert all(item["decision_sequence"] == identities[0]["decision_sequence"] for item in identities)

            with torch.inference_mode():
                actions, logprobs, entropy, values = policy.get_action_and_value(
                    obs_tensor, masks=masks, deterministic=True,
                    semantic_state=semantic_state,
                )
                replay_logprobs, replay_entropy, replay_values = policy.evaluate_actions(
                    obs_tensor, actions, masks, semantic_state=semantic_state,
                )
                bootstrap_values = policy.get_value(
                    obs_tensor, masks=masks, semantic_state=semantic_state,
                )
            torch.testing.assert_close(replay_logprobs, logprobs)
            torch.testing.assert_close(replay_entropy, entropy)
            torch.testing.assert_close(replay_values, values)
            torch.testing.assert_close(bootstrap_values, values)
            assert torch.isfinite(logprobs).all()
            assert torch.isfinite(entropy).all()
            assert torch.isfinite(values).all()

            action_array = np.ascontiguousarray(
                actions.detach().cpu().numpy(), dtype=np.int64
            ).reshape(1, 8, 6)
            next_observations, rewards, player_dones, infos = env.step(
                action_array, return_observations=False,
            )
            info = infos[0]
            result_snapshot = info["step_result_snapshot"]
            assert result_snapshot["decision_sequence"] == identities[0]["decision_sequence"] + 1
            assert result_snapshot["episode_id"] == identities[0]["episode_id"]
            assert np.isfinite(rewards).all()
            seen_rounds.add(int(result_snapshot["round"]))

            observation_hashes = tuple(
                hashlib.sha256(row.detach().cpu().contiguous().numpy().tobytes()).hexdigest()
                for row in obs_tensor
            )
            mask_hashes = []
            for player_id in range(8):
                digest = hashlib.sha256()
                for name in MASK_SHAPES:
                    digest.update(name.encode("utf-8"))
                    digest.update(b"\\x00")
                    digest.update(masks[name][player_id].detach().cpu().contiguous().numpy().tobytes())
                mask_hashes.append(digest.hexdigest())
            numeric = semantic_state["numeric"]
            champion_ids = semantic_state["champion_ids"]
            trait_ids = semantic_state["items"]["trait_ids"]
            semantic_content = tuple(
                hashlib.sha256(
                    numeric[index].detach().cpu().contiguous().numpy().tobytes()
                    + champion_ids[index].detach().cpu().contiguous().numpy().tobytes()
                    + trait_ids[index].detach().cpu().contiguous().numpy().tobytes()
                ).hexdigest()
                for index in range(8)
            )
            action_rows = tuple(tuple(int(value) for value in row) for row in action_array.reshape(8, 6))
            identity_rows = tuple(
                (item["episode_id"], item["decision_sequence"], item["player_id"], item["player_decision_sequence"])
                for item in identities
            )
            trace.append((identity_rows, observation_hashes, tuple(mask_hashes), semantic_content, action_rows))

            if bool(info.get("lobby_done", False)):
                break
            next_payload = env.native_ppo_input(native_catalog)
            assert next_payload is not None
            current_input = NativePPOInputBatch.from_native_payload(next_payload, torch.device("cpu"))

        assert len(seen_rounds) >= 3, (
            f"Replay não atravessou rounds suficientes: {sorted(seen_rounds)}"
        )
        return trace, sorted(seen_rounds)
    finally:
        env.close()


def test_native_multi_round_ppo_replay_is_deterministic_and_binds_observation_to_masks():
    first_trace, first_rounds = _run_native_ppo_identity_replay(seed=20261118)
    second_trace, second_rounds = _run_native_ppo_identity_replay(seed=20261118)

    assert first_rounds == second_rounds
    assert first_trace == second_trace


def test_native_multi_round_ppo_replay_survives_without_legacy_strategy_projection(monkeypatch):
    trace, rounds = _run_native_ppo_identity_replay(
        seed=20261118,
        decisions=40,
        monkeypatch=monkeypatch,
        disable_legacy_strategy_projection=True,
    )

    assert len(rounds) >= 3
    assert trace
