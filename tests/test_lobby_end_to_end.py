"""Smoke test da interface Python fina sobre a lobby nativa C++."""
import numpy as np
import pytest

from cpp_lobby_env import CppTFTLobbyWrapper
from reward_outcome_producers import build_action_outcome_events


def _assert_action_events_match_oracle(info, before_snapshot):
    oracle_events = build_action_outcome_events(
        before_snapshot=before_snapshot,
        after_snapshot=info["decision_snapshot"]["native_state_snapshot"],
        action_traces=info["action_trace"],
    )
    assert len(oracle_events) == len(info["action_outcome_events"]) == 8
    for native_event, oracle_event in zip(info["action_outcome_events"], oracle_events):
        assert native_event["action_type"] == oracle_event["action"]["type"]
        assert native_event["action_family"] == oracle_event["action"]["family"]
        assert native_event["handler_applied"] == oracle_event["action"]["handler_applied"]
        assert native_event["status_reason"] == oracle_event["action"]["status_reason"]
        facts = oracle_event["facts"]
        if facts["gold_delta"] is not None:
            assert native_event["gold_delta"] == facts["gold_delta"]
        if native_event["action_family"] == "purchase":
            expected_added_units = {unit["uuid"] for unit in facts["units_added"]}
            affected_units = set(native_event["affected_unit_uuids"])
            assert expected_added_units.issubset(affected_units)
            expected_auto_merge = any(delta["star"] > 1 and delta["count_delta"] > 0 for delta in facts["star_tier_count_deltas"])
            assert native_event["auto_merge"] is expected_auto_merge
            if expected_auto_merge:
                # The legacy oracle did not publish consumed UUIDs for BUY; the
                # native event must still expose every consumed copy.
                assert len(affected_units) > len(expected_added_units)
            else:
                assert affected_units == expected_added_units
        elif native_event["action_family"] == "sale":
            assert set(native_event["affected_unit_uuids"]) == {
                unit["uuid"] for unit in facts["units_removed"]
            }
            assert native_event["sale_proceeds"] == max(0, facts["gold_delta"] or 0)
        elif native_event["action_family"] in ("deploy", "positioning"):
            assert set(native_event["affected_unit_uuids"]) == {
                move["uuid"] for move in facts["board_unit_moves"]
            }
        elif native_event["action_family"] == "item_action":
            assert set(native_event["affected_unit_uuids"]) == {
                change["unit_uuid"] for change in facts["item_assignment_changes"]
            }
        elif native_event["action_family"] == "xp_purchase":
            assert native_event["xp_after"] - native_event["xp_before"] == facts["xp_delta"]
            assert native_event["level_after"] - native_event["level_before"] == facts["level_delta"]


def test_native_lobby_adapter_executes_a_step():
    lobby = CppTFTLobbyWrapper(seed=123)

    try:
        observations = lobby.reset(seed=123)
        assert observations.ndim == 2
        assert observations.shape[0] == 8
        assert np.isfinite(observations).all()

        # Todos os agentes passam; as regras e a resolução permanecem em C++.
        source_snapshot = lobby._engine.get_audit_snapshot()
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        next_observations, rewards, done, info = lobby.step(actions)

        assert next_observations.shape == observations.shape
        assert rewards.shape == (8,)
        assert np.isfinite(next_observations).all()
        assert np.isfinite(rewards).all()
        assert isinstance(done, bool)
        assert len(info["players"]) == 8
        assert info["round"] >= 1
        assert info["lobby_done"] is done
        assert info["action_context"]["contract_id"] == "tft.engine.action-context"
        assert info["action_context"]["contract_version"] == 1
        assert info["action_context"]["action_masks"].shape == (8, 1280)
        assert not info["action_context"]["action_masks"].flags.writeable
        assert len(info["action_outcome_events"]) == 8
        assert info["action_context"]["temporal_events"] == info["temporal_events"]
        assert len(info["temporal_events"]) == 8
        temporal_sequences = [event["global_sequence"] for event in info["temporal_events"]]
        assert temporal_sequences == sorted(set(temporal_sequences))
        action_temporal = {
            event["event_id"] for event in info["temporal_events"]
            if event["event_type"] == "action_outcome"
        }
        assert {event["event_id"] for event in info["action_outcome_events"]} == action_temporal
        snapshot = info["decision_snapshot"]["native_state_snapshot"]
        assert snapshot["temporal_contract_id"] == "tft.engine.temporal-history"
        assert snapshot["temporal_contract_version"] == 1
        assert snapshot["contract_version"] == 7
        assert snapshot["temporal_history_complete"] is True
        assert snapshot["temporal_retention_events"] == 256
        for player in snapshot["players"]:
            history = player["anti_loop_history"]
            assert history["contract_id"] == "tft.engine.anti-loop-history"
            assert len(history["state_visit_hashes"]) == len(history["state_visit_counts"])
            assert len(history["state_visit_hashes"]) == len(history["state_visit_rounds"])
            assert len(history["state_visit_hashes"]) == len(history["state_visit_repeated"])
            assert len(history["position_history"]) == len(history["position_history_hashes"])
            for position, fingerprint in zip(history["position_history"], history["position_history_hashes"]):
                assert position["fingerprint"] == fingerprint
                assert len(position["board_unit_identities"]) == 28
                assert len(position["bench_unit_identities"]) == 9
        _assert_action_events_match_oracle(info, source_snapshot)
        for player_id, event in enumerate(info["action_outcome_events"]):
            assert event["contract_id"] == "tft.engine.action-outcome-event"
            assert event["player_id"] == player_id
            assert event["action_family"] == "pass"
            assert event["action_type"] == 6
            assert event["handler_applied"] is True
            assert event["status_reason"] == "applied"
            assert event["outcome_player_decision_sequence"] == info["decision_snapshot"]["player_decision_sequences"][player_id]
    finally:
        lobby.close()


def _buy_first_shop_unit(lobby):
    assert lobby._engine.set_player_economy_for_testing(0, 10, 2, 0)
    masks = lobby._engine.get_action_masks()[0]
    legal_slots = np.flatnonzero(masks["shop_mask"])
    assert legal_slots.size
    actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
    actions[0] = [0, int(legal_slots[0]), 0, 0, 0, 0]
    before_snapshot = lobby._engine.get_audit_snapshot()
    _, _, _, info = lobby.step(actions)
    _assert_action_events_match_oracle(info, before_snapshot)
    purchase = info["action_outcome_events"][0]
    unit_transitions = [event for event in info["temporal_events"]
                        if event["event_type"] == "unit_transition" and event["player_id"] == 0]
    assert {event["unit_uuid"] for event in unit_transitions} == set(purchase["affected_unit_uuids"])
    gold_transitions = [event for event in info["temporal_events"]
                        if event["event_type"] == "resource_transition"
                        and event["player_id"] == 0 and event["resource"] == "gold"]
    assert len(gold_transitions) == 1
    assert gold_transitions[0]["delta"] == purchase["gold_delta"]
    assert gold_transitions[0]["value_before"] == purchase["gold_before"]
    assert gold_transitions[0]["value_after"] == purchase["gold_after"]
    return info


def test_native_action_event_covers_item_equip_handler():
    lobby = CppTFTLobbyWrapper(seed=124)
    try:
        lobby.reset(seed=124)
        _buy_first_shop_unit(lobby)
        assert lobby.grant_completed_item(0, "TFT_Item_AdaptiveHelm")
        masks = lobby._engine.get_action_masks()
        inventory_slots = np.flatnonzero(masks[0]["item_inventory_mask"])
        target_slots = np.flatnonzero(masks[0]["item_target_mask"])
        assert inventory_slots.size and target_slots.size

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [7, int(inventory_slots[0]), int(target_slots[0]), 0, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "item_action"
        assert event["item_action_kind"] == "equip_inventory_item"
        assert event["item_id"] == "TFT_Item_AdaptiveHelm"
        item_transition = next(row for row in info["temporal_events"] if row["event_type"] == "item_transition")
        assert item_transition["causal_event_id"] == event["event_id"]
        assert item_transition["transition_kind"] == event["item_action_kind"]
        assert item_transition["resource"] == event["item_id"]
        assert item_transition["unit_uuid"] in event["affected_unit_uuids"]
        assert event["affected_unit_uuids"]
    finally:
        lobby.close()


def test_native_action_event_covers_item_craft_handler():
    lobby = CppTFTLobbyWrapper(seed=125)
    try:
        lobby.reset(seed=125)
        _buy_first_shop_unit(lobby)
        assert lobby.grant_item_component(0, "TFT_Item_BFSword")
        assert lobby.grant_item_component(0, "TFT_Item_ChainVest")
        masks = lobby._engine.get_action_masks()
        pair_masks = np.asarray(masks[0]["item_component_pair_masks"])
        first, second = np.where(pair_masks)
        target_slots = np.flatnonzero(masks[0]["item_target_mask"])
        assert first.size and target_slots.size

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [8, int(first[0]), int(second[0]), int(target_slots[0]), 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "item_action"
        assert event["item_action_kind"] == "craft_and_equip"
        assert event["first_component_id"] == "TFT_Item_BFSword"
        assert event["second_component_id"] == "TFT_Item_ChainVest"
        assert event["item_id"]
        item_transition = next(row for row in info["temporal_events"] if row["event_type"] == "item_transition")
        assert item_transition["causal_event_id"] == event["event_id"]
        assert item_transition["transition_kind"] == event["item_action_kind"]
        assert item_transition["resource"] == event["item_id"]
        assert event["affected_unit_uuids"]
    finally:
        lobby.close()


def test_native_preflight_rejection_is_a_factual_event_without_state_advance():
    lobby = CppTFTLobbyWrapper(seed=126)
    try:
        lobby.reset(seed=126)
        before = lobby._engine.get_audit_snapshot()["snapshot_sequence"]
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [0, 99, 0, 0, 0, 0]

        with pytest.raises(ValueError, match="Native action preflight rejected") as rejected:
            lobby.step(actions)

        context = rejected.value.action_context
        assert context["contract_id"] == "tft.engine.action-context"
        assert context["rejected"] is True
        assert context["decision_advanced"] is False
        events = context["events"]
        assert len(events) == 8
        assert events[0]["mask_permitted"] is False
        assert events[0]["preflight_accepted"] is False
        assert events[0]["handler_applied"] is False
        assert events[0]["decision_advanced"] is False
        assert events[0]["execution_status"] == "rejected"
        assert events[0]["status_reason"]
        assert events[1]["mask_permitted"] is True
        assert lobby._engine.get_audit_snapshot()["snapshot_sequence"] == before
    finally:
        lobby.close()


def test_native_action_event_reports_capacity_noop_without_fabricated_effect():
    lobby = CppTFTLobbyWrapper(seed=127)
    try:
        lobby.reset(seed=127)
        champion_api_name = next(iter(lobby._engine.get_champion_id_map()))
        assert lobby._engine.set_player_economy_for_testing(0, 0, 1, 0)
        assert lobby._engine.set_unit_for_testing(0, True, 0, champion_api_name)
        assert lobby._engine.set_unit_for_testing(0, False, 0, champion_api_name)
        masks = lobby._engine.get_action_masks()[0]
        assert masks["type_mask"][3] == 1
        assert masks["bench_move_source_mask"][0] == 1

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        # The board has reached level capacity; moving the bench unit to an
        # empty slot is structurally valid but produces an explicit no-op.
        actions[0] = [3, 0, 0, 1, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["mask_permitted"] is False
        assert event["preflight_accepted"] is True
        assert event["handler_applied"] is False
        assert event["status_reason"] == "board_capacity_limit"
        assert event["execution_status"] == "no_effect"
        assert event["candidate_unit_uuids"]
        assert event["affected_unit_uuids"] == []
    finally:
        lobby.close()


def test_native_action_event_tracks_both_entities_in_board_swap():
    lobby = CppTFTLobbyWrapper(seed=128)
    try:
        lobby.reset(seed=128)
        champion_names = list(lobby._engine.get_champion_id_map())
        assert len(champion_names) >= 2
        assert lobby._engine.set_unit_for_testing(0, True, 0, champion_names[0])
        assert lobby._engine.set_unit_for_testing(0, True, 1, champion_names[1])
        masks = lobby._engine.get_action_masks()[0]
        move_matrix = np.asarray(masks["board_move_target_masks"]).reshape(28, 28)
        sources, destinations = np.where(move_matrix)
        assert sources.size

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [4, 0, 0, 0, int(sources[0]), int(destinations[0])]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "positioning"
        assert event["handler_applied"] is True
        assert len(event["candidate_unit_uuids"]) == 2
        assert len(event["affected_unit_uuids"]) == 2
        assert len(set(event["affected_unit_uuids"])) == 2
    finally:
        lobby.close()


def test_native_action_event_covers_anvil_choice_without_unit_target():
    lobby = CppTFTLobbyWrapper(seed=129)
    try:
        lobby.reset(seed=129)
        assert lobby._engine.grant_component_anvil_for_testing(
            0, ["TFT_Item_BFSword", "TFT_Item_ChainVest"]
        )
        masks = lobby._engine.get_action_masks()[0]
        assert masks["type_mask"][7] == 1
        options = np.flatnonzero(masks["item_inventory_mask"])
        assert options.size == 2
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [7, int(options[1]), 0, 0, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "item_action"
        assert event["item_action_kind"] == "anvil_component_choice"
        assert event["execution_status"] == "applied"
        assert event["item_id"] == "TFT_Item_ChainVest"
        assert event["handler_applied"] is True
        assert event["affected_unit_uuids"] == []
    finally:
        lobby.close()


def test_native_action_event_reports_auto_merge_and_all_consumed_unit_uuids():
    lobby = CppTFTLobbyWrapper(seed=130)
    try:
        lobby.reset(seed=130)
        assert lobby._engine.set_player_economy_for_testing(0, 10, 2, 0)
        champion_api_name = next(iter(lobby._engine.get_champion_id_map()))
        assert lobby._engine.set_unit_for_testing(0, False, 0, champion_api_name)
        assert lobby._engine.set_unit_for_testing(0, False, 1, champion_api_name)
        assert lobby._engine.set_shop_offer_for_testing(0, 0, champion_api_name)

        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [0, 0, 0, 0, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "purchase"
        assert event["handler_applied"] is True
        assert event["auto_merge"] is True
        assert event["execution_status"] == "applied"
        assert len(event["candidate_unit_uuids"]) == 1
        assert event["candidate_unit_uuids"][0] in event["affected_unit_uuids"]
        assert len(event["affected_unit_uuids"]) == 3
        assert len(set(event["affected_unit_uuids"])) == 3
    finally:
        lobby.close()


def test_native_action_event_reports_eliminated_player_pass_only_transition():
    lobby = CppTFTLobbyWrapper(seed=131)
    try:
        lobby.reset(seed=131)
        assert lobby._engine.set_player_alive_for_testing(0, False)
        masks = lobby._engine.get_action_masks()[0]
        assert masks["type_mask"][6] == 1
        assert sum(masks["type_mask"]) == 1
        assert masks["shop_mask"][0] == 1
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == "pass"
        assert event["mask_permitted"] is True
        assert event["preflight_accepted"] is True
        assert event["handler_applied"] is False
        assert event["status_reason"] == "player_eliminated"
        assert event["execution_status"] == "not_processed"
        assert event["decision_advanced"] is True
    finally:
        lobby.close()


def test_native_action_event_oracle_parity_for_deployment_and_sale():
    lobby = CppTFTLobbyWrapper(seed=133)
    try:
        lobby.reset(seed=133)
        _buy_first_shop_unit(lobby)
        masks = lobby.get_packed_action_masks_for_training()
        source_slots = np.flatnonzero(masks[0, 863:872])
        assert source_slots.size
        source = int(source_slots[0])
        targets = np.flatnonzero(masks[0, 872 + source * 28:872 + (source + 1) * 28])
        assert targets.size
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [3, 0, source, int(targets[0]), 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, deployed = lobby.step(actions)
        _assert_action_events_match_oracle(deployed, before_snapshot)
        assert deployed["action_outcome_events"][0]["action_family"] == "deploy"

        lobby.reset(seed=135)
        _buy_first_shop_unit(lobby)
        masks = lobby.get_packed_action_masks_for_training()
        bench_slots = np.flatnonzero(masks[0, 14:23])
        assert bench_slots.size
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [5, 0, int(bench_slots[0]), 0, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, sold = lobby.step(actions)
        _assert_action_events_match_oracle(sold, before_snapshot)
        assert sold["action_outcome_events"][0]["action_family"] == "sale"
    finally:
        lobby.close()


@pytest.mark.parametrize(("action_type", "family"), [(1, "reroll"), (2, "xp_purchase")])
def test_native_action_event_oracle_parity_for_economic_actions(action_type, family):
    lobby = CppTFTLobbyWrapper(seed=134 + action_type)
    try:
        lobby.reset(seed=134 + action_type)
        assert lobby._engine.set_player_economy_for_testing(0, 10, 5, 0)
        masks = lobby._engine.get_action_masks()[0]
        assert bool(masks["type_mask"][action_type])
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        actions[0] = [action_type, 0, 0, 0, 0, 0]
        before_snapshot = lobby._engine.get_audit_snapshot()
        _, _, _, info = lobby.step(actions)
        _assert_action_events_match_oracle(info, before_snapshot)
        event = info["action_outcome_events"][0]
        assert event["action_family"] == family
        if action_type == 1:
            assert len(event["candidate_unit_uuids"]) == 5
        else:
            assert event["candidate_unit_uuids"] == []
    finally:
        lobby.close()


def test_native_temporal_history_links_delayed_economy_and_resets_by_episode():
    lobby = CppTFTLobbyWrapper(seed=901)
    try:
        lobby.reset(seed=901)
        # A real purchase creates a board/economy source event. Complete the
        # remaining 14 preparation actions so the native round actually resolves.
        first_info = _buy_first_shop_unit(lobby)
        last_info = None
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        for _ in range(14):
            _, _, _, last_info = lobby.step(actions)
        assert last_info is not None
        delayed = [event for event in last_info["temporal_events"]
                   if event["event_type"] == "economy_resolution"]
        assert delayed
        source_action_ids = {event["event_id"] for event in first_info["temporal_events"]
                             if event["event_type"] == "action_outcome"}
        assert all(event["delayed"] for event in delayed)
        player_zero_income = [event for event in delayed if event["player_id"] == 0]
        other_income = [event for event in delayed if event["player_id"] != 0]
        assert len(player_zero_income) == 1
        assert player_zero_income[0]["causal_event_id"] in source_action_ids
        assert all(not event["causal_event_id"] for event in other_income)
        assert all(event["source_player_decision_sequence"] <
                   event["observed_player_decision_sequence"] for event in player_zero_income)
        assert any(event["event_type"] == "round_transition" and event["scope"] == "lobby"
                   for event in last_info["temporal_events"])

        old_episode = last_info["decision_snapshot"]["episode_id"]
        lobby.reset(seed=902)
        reset_snapshot = lobby._engine.get_audit_snapshot()
        assert reset_snapshot["episode_id"] == old_episode + 1
        assert reset_snapshot["temporal_events"] == []
        assert reset_snapshot["temporal_history_complete"] is True
    finally:
        lobby.close()


def test_native_temporal_history_is_bounded_and_expires_old_rounds():
    lobby = CppTFTLobbyWrapper(seed=904)
    try:
        lobby.reset(seed=904)
        for player_id in range(8):
            assert lobby._engine.set_player_hp_for_testing(player_id, 10000.0)
        actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        last_info = None
        for _ in range(90):
            _, _, done, last_info = lobby.step(actions)
            if done:
                break
        assert last_info is not None
        snapshot = last_info["decision_snapshot"]["native_state_snapshot"]
        history = snapshot["temporal_events"]
        assert len(history) <= snapshot["temporal_retention_events"] == 256
        assert snapshot["temporal_history_complete"] is False
        assert history
        latest_round = max(event["round"] for event in history)
        assert min(event["round"] for event in history) >= latest_round - 7
        assert [event["global_sequence"] for event in history] == sorted(
            event["global_sequence"] for event in history
        )
    finally:
        lobby.close()
