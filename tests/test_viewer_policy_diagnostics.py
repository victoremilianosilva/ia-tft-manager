"""The viewer's opt-in policy diagnostics must not change inference outputs."""
import torch

from policy import TFTPolicy
from semantic_fixtures import semantic_policy_state

def _complete_mask_bundle(masks, batch_size, device="cpu"):
    """Build full native mask snapshots for focused Policy unit fixtures."""
    shapes = {
        "type_mask": (9,), "shop_mask": (5,), "bench_source_mask": (9,),
        "board_target_mask": (28,), "board_source_mask": (28,),
        "board_move_target_masks": (28, 28), "bench_move_source_mask": (9,),
        "bench_to_board_target_masks": (9, 28), "item_inventory_mask": (9,),
        "item_component_first_mask": (10,), "item_component_pair_masks": (10, 10),
        "item_target_mask": (37,),
    }
    result = {
        key: torch.zeros((batch_size, *shape), dtype=torch.bool, device=device)
        for key, shape in shapes.items()
    }
    # PASS is the safe neutral action for fixture rows that do not target a branch.
    result["type_mask"][:, 6] = True
    for key, value in masks.items():
        result[key] = value
    return result



def _fixture():
    torch.manual_seed(781)
    policy = TFTPolicy(obs_dim=1, action_dims=[9, 5, 9, 28, 28, 28], hidden_size=64)
    obs = torch.zeros(2, 1, dtype=torch.float32)
    semantic_state = semantic_policy_state(2)
    masks = {
        "type_mask": torch.zeros(2, 9, dtype=torch.bool),
        "shop_mask": torch.ones(2, 5, dtype=torch.bool),
        "bench_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "bench_move_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "bench_to_board_target_masks": torch.ones(2, 9, 28, dtype=torch.bool),
        "board_target_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_source_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_move_target_masks": torch.ones(2, 28, 28, dtype=torch.bool),
    }
    masks = _complete_mask_bundle(masks, obs.shape[0])
    masks["type_mask"][0, 0] = True  # BUY
    masks["type_mask"][1, 4] = True  # MOVE_BOARD
    return policy.eval(), obs, masks, semantic_state


def test_diagnostics_do_not_change_deterministic_actions_or_values():
    policy, obs, masks, semantic_state = _fixture()
    weights_before = {name: value.detach().clone() for name, value in policy.state_dict().items()}
    with torch.inference_mode():
        normal = policy.get_action_and_value(obs, masks=masks, deterministic=True, semantic_state=semantic_state)
        diagnostic = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, deterministic=True, semantic_state=semantic_state
        )
    for expected, actual in zip(normal, diagnostic[:4]):
        assert torch.equal(expected, actual)
    assert len(diagnostic[4]) == 2
    assert all(torch.equal(weights_before[name], value) for name, value in policy.state_dict().items())
    type_diagnostic = next(item for item in diagnostic[4][0] if item["head"] == "type")
    assert type_diagnostic["pre_mask_logits"] is not None
    assert len(type_diagnostic["pre_mask_logits"]) == len(type_diagnostic["logits"])
    for index, (before_mask, after_mask, allowed) in enumerate(zip(
        type_diagnostic["pre_mask_logits"],
        type_diagnostic["logits"],
        type_diagnostic["mask"],
    )):
        if allowed:
            assert before_mask == after_mask
        else:
            assert after_mask == torch.finfo(torch.float32).min

    assert {item["head"] for item in diagnostic[4][0]} == {"type", "shop_slot"}
    assert {item["head"] for item in diagnostic[4][1]} == {
        "type", "board_source", "board_move_target"
    }
    for player in diagnostic[4]:
        for item in player:
            assert abs(sum(item["probabilities"]) - 1.0) < 1e-5
            assert 0.0 <= item["selected_probability"] <= 1.0
            assert len(item["logits"]) == len(item["probabilities"])
            assert all(isinstance(value, float) for value in item["logits"])
            assert len(item["top_choices"]) == 3


def test_diagnostics_do_not_consume_extra_rng_in_stochastic_mode():
    policy, obs, masks, semantic_state = _fixture()
    torch.manual_seed(9912)
    with torch.inference_mode():
        normal = policy.get_action_and_value(obs, masks=masks, deterministic=False, semantic_state=semantic_state)
    torch.manual_seed(9912)
    with torch.inference_mode():
        diagnostic = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, deterministic=False, semantic_state=semantic_state
        )
    for expected, actual in zip(normal, diagnostic[:4]):
        assert torch.equal(expected, actual)


def test_neural_activation_trace_uses_same_encode_forward_and_is_bounded():
    policy, obs, _masks, semantic_state = _fixture()
    entities = policy._semantic_entity_features(semantic_state, obs)
    with torch.inference_mode():
        normal = policy.encode(obs, semantic_state=semantic_state, semantic_entities=entities)
        diagnostic, trace = policy.encode(
            obs, semantic_state=semantic_state, semantic_entities=entities,
            return_diagnostics=True,
        )
    assert torch.equal(normal, diagnostic)
    assert trace["contract_id"] == "tft.ppo.neural-activation-trace.v1"
    assert trace["source"] == "native_ppo_forward_pass"
    assert [layer["name"] for layer in trace["layers"]] == [
        "board_cnn", "semantic_encoder", "fusion", "encoded"
    ]
    for layer in trace["layers"]:
        assert len(layer["values"]) == 24
        assert all(-1.0 <= value <= 1.0 for value in layer["values"])


def test_viewer_requires_current_critic_mask_checkpoint_identity():
    import pytest
    from action_contract import build_critic_mask_input_checkpoint_contract
    from viewer.session import _validate_critic_mask_checkpoint_payload

    state = {
        "value_head.weight": torch.zeros(1, 96),
        "critic_mask_encoder.weight": torch.zeros(64, 1280),
        "critic_mask_encoder.bias": torch.zeros(64),
    }
    contract = build_critic_mask_input_checkpoint_contract()
    _validate_critic_mask_checkpoint_payload(
        {"critic_mask_input_contract": contract}, state
    )

    with pytest.raises(ValueError, match="obrigatório"):
        _validate_critic_mask_checkpoint_payload({}, state)
    with pytest.raises(ValueError, match="não contém"):
        _validate_critic_mask_checkpoint_payload(
            {"critic_mask_input_contract": contract},
            {"value_head.weight": torch.zeros(1, 96)},
        )


def test_viewer_requires_complete_semantic_projection_and_exact_catalog_identity():
    import pytest
    from semantic_observation import build_semantic_state_checkpoint_contract
    from viewer.session import _validate_semantic_checkpoint_payload

    catalog = {"TFT_Example": 7}
    contract = build_semantic_state_checkpoint_contract(catalog)
    state = {
        "semantic_id_embedding.weight": torch.zeros(9, 16),
        "semantic_trait_embedding.weight": torch.zeros(65537, 16),
        "semantic_encoder.0.weight": torch.zeros(256, 3034),
        "semantic_encoder.0.bias": torch.zeros(256),
        "semantic_encoder.2.weight": torch.zeros(512, 256),
        "semantic_encoder.2.bias": torch.zeros(512),
    }
    _validate_semantic_checkpoint_payload(
        {"semantic_state_contract": contract}, state, catalog
    )
    with pytest.raises(ValueError, match="obrigatório"):
        _validate_semantic_checkpoint_payload({}, state, catalog)
    partial_state = dict(state)
    partial_state.pop("semantic_encoder.2.bias")
    with pytest.raises(ValueError, match="completo"):
        _validate_semantic_checkpoint_payload(
            {"semantic_state_contract": contract}, partial_state, catalog
        )
    with pytest.raises(ValueError, match="catalog"):
        _validate_semantic_checkpoint_payload(
            {"semantic_state_contract": contract}, state, {"TFT_Example": 8}
        )


def test_viewer_accepts_only_a_complete_native_checkpoint_lineage():
    import pytest
    from action_contract import (
        build_action_mask_checkpoint_contract,
        build_critic_mask_input_checkpoint_contract,
    )
    from checkpoint_contract import (
        build_checkpoint_lineage_contract,
        build_native_ppo_input_contract,
    )
    from reward_contract import build_reward_checkpoint_contract
    from semantic_observation import (
        build_semantic_state_checkpoint_contract,
        catalog_identity,
    )
    from viewer.session import _validate_viewer_checkpoint_payload

    catalog = {"TFT_Example": 7}
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=[9, 5, 9, 28, 28, 28],
        hidden_size=32,
        semantic_vocab_size=catalog_identity(catalog)["vocab_size"],
    )
    state = policy.state_dict()
    action_contract = build_action_mask_checkpoint_contract()
    critic_contract = build_critic_mask_input_checkpoint_contract()
    semantic_contract = build_semantic_state_checkpoint_contract(catalog)
    native_contract = build_native_ppo_input_contract()
    reward_contract = build_reward_checkpoint_contract()
    payload = {
        "policy": state,
        "action_mask_contract": action_contract,
        "critic_mask_input_contract": critic_contract,
        "semantic_state_contract": semantic_contract,
        "native_ppo_input_contract": native_contract,
        "reward_contract": reward_contract,
        "training_run_manifest": {
            "policy": {
                "observation_carrier_dim": 1,
                "semantic_encoder_input_dim": int(policy.semantic_encoder[0].in_features),
            },
        },
        "checkpoint_contract": build_checkpoint_lineage_contract(
            state,
            action_contract,
            critic_contract,
            semantic_contract,
            reward_contract,
            native_contract,
        ),
    }

    _validate_viewer_checkpoint_payload(payload, state, catalog, policy.state_dict())
    assert payload["checkpoint_contract"]["contract"]["policy_architecture"]["hidden_size"] == 32

    incomplete = dict(payload)
    incomplete.pop("native_ppo_input_contract")
    with pytest.raises(ValueError, match="native_ppo_input_contract"):
        _validate_viewer_checkpoint_payload(
            incomplete, state, catalog, policy.state_dict()
        )



def test_viewer_persists_action_grounded_unit_intents_and_separate_comparison():
    from viewer.session import _unit_intent_audit

    semantic_state = semantic_policy_state(1)
    action = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)

    diagnostics, comparison = _unit_intent_audit(action, semantic_state)

    assert diagnostics["contract_id"] == "tft.ppo.action-grounded-unit-intent.v1"
    assert diagnostics["source"] == "ppo_sampled_action_and_native_semantic_state"
    assert len(diagnostics["predicted_by_entity_slot"]) == 1
    assert len(diagnostics["predicted_by_entity_slot"][0]) == len(
        diagnostics["evaluator_labels_by_entity_slot"][0]
    )
    assert len(diagnostics["predicted_by_entity_slot"][0]) > 0
    assert comparison["contract_id"] == "tft.ppo.unit-intent-comparison.v1"
    assert comparison["compared_count"] <= comparison["evaluator_labeled_count"]
    if comparison["compared_count"]:
        assert comparison["agreement"] == (
            comparison["match_count"] / comparison["compared_count"]
        )
    else:
        assert comparison["agreement"] is None
