import pytest
import torch

from action_contract import (
    ACTION_CONTRACT_HASH,
    ACTION_CONTRACT_PAYLOAD,
    ACTION_CONTRACT_ID,
    ACTION_CONTRACT_VERSION,
    MASK_CONTRACT_HASH,
    MASK_CONTRACT_ID,
    MASK_CONTRACT_VERSION,
    build_action_mask_checkpoint_contract,
    validate_action_mask_checkpoint_contract,
)
from policy import TFTPolicy


def test_action_and_mask_contracts_have_independent_stable_hashes():
    first = build_action_mask_checkpoint_contract()
    second = build_action_mask_checkpoint_contract()

    assert first == second
    assert first["action_contract"]["sha256"] == ACTION_CONTRACT_HASH
    assert first["mask_contract"]["sha256"] == MASK_CONTRACT_HASH
    assert ACTION_CONTRACT_HASH != MASK_CONTRACT_HASH
    assert ACTION_CONTRACT_PAYLOAD["base_action_dims"] == [9, 5, 9, 28, 28, 28]
    assert ACTION_CONTRACT_PAYLOAD["argument_head_dimensions"]["item_target"] == 37


def test_checkpoint_contract_rejects_changed_action_or_mask_semantics():
    manifest = build_action_mask_checkpoint_contract()
    validate_action_mask_checkpoint_contract(manifest)

    changed_action = dict(manifest)
    changed_action["action_contract"] = dict(manifest["action_contract"])
    changed_action["action_contract"]["sha256"] = "0" * 64
    with pytest.raises(ValueError, match="action_contract incompatível"):
        validate_action_mask_checkpoint_contract(changed_action)

    changed_mask = dict(manifest)
    changed_mask["mask_contract"] = dict(manifest["mask_contract"])
    changed_mask["mask_contract"]["version"] = 2
    with pytest.raises(ValueError, match="mask_contract incompatível"):
        validate_action_mask_checkpoint_contract(changed_mask)


def test_every_action_type_accepts_its_canonical_six_integer_encoding(action):
    tensor = torch.tensor([action], dtype=torch.long)
    TFTPolicy._validate_canonical_action_parameters(tensor)


@pytest.mark.parametrize("action_type", range(9))
def test_action_contract_preserves_all_six_integer_payload_slots(action_type):
    # The transport record is not normalized by guessing which slots are
    # inactive. Action-specific semantics are validated by their own heads.
    tensor = torch.tensor([[action_type, 2, 3, 4, 5, 6]], dtype=torch.long)
    TFTPolicy._validate_canonical_action_parameters(tensor)


def test_action_validation_rejects_float_indices_instead_of_coercing():
    actions = torch.tensor([1.0], dtype=torch.float32)
    mask = torch.tensor([[True, True]], dtype=torch.bool)
    with pytest.raises(TypeError, match="torch.int64"):
        TFTPolicy._validate_selected_actions(actions, mask, "test")
