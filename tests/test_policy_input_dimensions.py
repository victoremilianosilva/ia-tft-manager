import numpy as np
import pytest

from action_contract import ACTION_DIMS
from policy import TFTPolicy
from semantic_observation import (
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_STATE_CONTRACT_VERSION,
    build_policy_input_dimension_contract,
)
from viewer.session import _validate_checkpoint_observation_dimensions


def _semantic_contract():
    return {
        "contract": {
            "contract_id": SEMANTIC_STATE_CONTRACT_ID,
            "version": SEMANTIC_STATE_CONTRACT_VERSION,
        },
        "sha256": "a" * 64,
    }


def _policy():
    return TFTPolicy(
        obs_dim=1,
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=2,
    )


def _payload(policy, carrier_dim=1, declared_dimensions=None):
    identity = {"observation_carrier_dim": carrier_dim}
    if declared_dimensions is not None:
        identity["input_dimensions"] = declared_dimensions
    return {
        "training_run_manifest": {"policy": identity},
        "policy": policy.state_dict(),
        "semantic_state_contract": _semantic_contract(),
    }


def test_policy_input_dimension_contract_separates_neutral_carrier_from_semantic_state():
    policy = _policy()
    contract = build_policy_input_dimension_contract(
        1, _semantic_contract(), int(policy.semantic_encoder[0].in_features)
    )

    assert contract["observation_carrier"] == {
        "shape": ["agent", 1],
        "dtype": "float32",
        "dimension": 1,
        "role": "neutral_scalar_carrier",
        "semantic_features": False,
    }
    assert contract["semantic_state"]["numeric"]["shape"] == ["agent", SEMANTIC_NUMERIC_DIM]
    assert contract["semantic_state"]["champion_ids"]["shape"] == ["agent", 42]
    assert contract["semantic_state"]["trait_ids"]["shape"] == ["agent", 42, 10]
    assert contract["policy_encoder"]["semantic_encoder_input_dim"] == 3305


def test_policy_input_dimension_contract_rejects_wrong_carrier_dimension():
    with pytest.raises(ValueError, match="exactly one neutral scalar"):
        build_policy_input_dimension_contract(64, _semantic_contract(), 3304)


def test_policy_input_dimension_contract_rejects_missing_semantic_contract():
    with pytest.raises(TypeError, match="must be a mapping"):
        build_policy_input_dimension_contract(1, None, 3304)


def test_viewer_cross_checks_runtime_carrier_against_checkpoint_manifest():
    policy = _policy()
    payload = _payload(policy)

    dimensions, source, checkpoint_dim = _validate_checkpoint_observation_dimensions(
        payload, np.zeros((8, 1), dtype=np.float32), policy
    )

    assert checkpoint_dim == 1
    assert source == "checkpoint_carrier_identity_plus_versioned_semantic_contract_and_policy_weights"
    assert dimensions["observation_carrier"]["dimension"] == 1
    assert dimensions["semantic_state"]["numeric"]["shape"] == ["agent", SEMANTIC_NUMERIC_DIM]


def test_viewer_rejects_missing_checkpoint_carrier_dimension_without_defaulting():
    policy = _policy()
    payload = _payload(policy)
    payload["training_run_manifest"]["policy"].pop("observation_carrier_dim")

    with pytest.raises(ValueError, match="sem policy.observation_carrier_dim explícito"):
        _validate_checkpoint_observation_dimensions(
            payload, np.zeros((8, 1), dtype=np.float32), policy
        )


def test_viewer_rejects_checkpoint_and_engine_carrier_mismatch():
    policy = _policy()
    payload = _payload(policy, carrier_dim=64)

    with pytest.raises(ValueError, match="incompatível entre checkpoint e Engine"):
        _validate_checkpoint_observation_dimensions(
            payload, np.zeros((8, 1), dtype=np.float32), policy
        )


def test_viewer_rejects_declared_input_shapes_that_disagree_with_checkpoint():
    policy = _policy()
    declared = build_policy_input_dimension_contract(
        1, _semantic_contract(), int(policy.semantic_encoder[0].in_features)
    )
    declared["semantic_state"]["numeric"]["shape"] = ["agent", 1]
    payload = _payload(policy, declared_dimensions=declared)

    with pytest.raises(ValueError, match="divergem do contrato semântico"):
        _validate_checkpoint_observation_dimensions(
            payload, np.zeros((8, 1), dtype=np.float32), policy
        )
