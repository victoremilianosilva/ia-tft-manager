"""Versioned rollout contract for hierarchical PPO decisions.

The rollout is ephemeral and is not checkpointed. Legacy checkpoints therefore
migrate from the action-only rollout schema without resetting policy or optimizer
state; checkpoints that already contain strategic policy parameters must declare
this contract explicitly.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
import hashlib
from numbers import Integral


HIERARCHICAL_ROLLOUT_CONTRACT_ID = "tft.ppo.hierarchical-rollout.v1"
HIERARCHICAL_ROLLOUT_CONTRACT_VERSION = 1
STRATEGY_CHOICES = (
    "PRESERVE_WIN_STREAK",
    "ACCUMULATE_RESOURCES",
    "EMERGENCY_INVESTMENT",
    "PRESERVE_LOSS_STREAK",
    "STABILIZE_BOARD",
)
STRATEGY_NATIVE_CONTRACT_ID = "tft.ppo.economic-strategy.v1"
UNKNOWN_STRATEGY = -1
UNKNOWN_PLAN_VERSION = -1
UNKNOWN_TARGET_LEVEL = -1


def build_composition_plan_metadata(semantic_identities: Sequence):
    """Extract immutable composition/target-plan provenance for PPO rollout rows.

    The target-level plan revision is packed as the minor revision under the
    active composition revision. This yields a monotonic combined version when
    either the composition or its target-level plan is revised.
    """
    if isinstance(semantic_identities, (str, bytes)) or not isinstance(
        semantic_identities, Sequence
    ):
        raise TypeError("semantic identities must be an indexed sequence")

    identities = []
    versions = []
    target_levels = []
    for identity in semantic_identities:
        if not isinstance(identity, Mapping):
            raise TypeError("semantic identity rows must be mappings")
        provenance = identity.get("strategic_owner_provenance", {})
        if not isinstance(provenance, Mapping):
            raise TypeError("strategic owner provenance must be a mapping")

        composition_id = provenance.get("active_composition_id")
        composition_valid = provenance.get("active_composition_valid") is True
        if composition_valid and composition_id not in (None, ""):
            composition_version = provenance.get("active_composition_version")
            target_plan_version = provenance.get("composition_target_level_plan_version")
            if (
                isinstance(composition_version, bool)
                or not isinstance(composition_version, Integral)
                or composition_version < 0
                or isinstance(target_plan_version, bool)
                or not isinstance(target_plan_version, Integral)
                or target_plan_version < 0
                or composition_version > 0x1FFFFF
                or target_plan_version > 0xFFFFFFFF
            ):
                raise ValueError("composition and target-level revisions must fit exact float64 rollout version storage")
            identities.append(hashlib.sha256(str(composition_id).encode("utf-8")).hexdigest())
            versions.append((int(composition_version) << 32) | int(target_plan_version))
        else:
            identities.append(None)
            versions.append(UNKNOWN_PLAN_VERSION)

        if provenance.get("composition_target_level_valid") is True:
            target_level = provenance.get("composition_target_level")
            if (
                isinstance(target_level, bool)
                or not isinstance(target_level, Integral)
                or not 1 <= target_level <= 10
            ):
                raise ValueError("valid composition target levels must be integers from 1 through 10")
            target_levels.append(int(target_level))
        else:
            target_levels.append(UNKNOWN_TARGET_LEVEL)

    return identities, versions, target_levels


def build_hierarchical_rollout_contract() -> dict:
    return {
        "contract_id": HIERARCHICAL_ROLLOUT_CONTRACT_ID,
        "contract_version": HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
        "strategy_choices": list(STRATEGY_CHOICES),
        "strategy_decision_scope": "one-player-one-rollout-transition",
        "strategy_logprob_scope": "strategic-decision-rows-only",
        "active_strategy_scope": "every-action-row",
        "previous_strategy_scope": "pre-decision-context-no-label-leakage",
        "composition_plan_identity": "sha256-hex-or-null",
        "composition_plan_version": "monotonic-per-player-episode",
        "target_level_unknown": UNKNOWN_TARGET_LEVEL,
        "strategy_unknown": UNKNOWN_STRATEGY,
        "strategy_advantage": "segment-gae-between-strategic-decisions-v1",
        "sequence_replay": "ordered-per-player-chunks-without-padding-v1",
        "checkpoint_policy": "ephemeral-rollout-schema-migrates-action-only-v0",
    }


def validate_hierarchical_rollout_contract(contract: Mapping) -> None:
    if not isinstance(contract, Mapping):
        raise TypeError("hierarchical_rollout_contract must be a mapping")
    if dict(contract) != build_hierarchical_rollout_contract():
        raise ValueError("hierarchical rollout contract is incompatible")


def validate_hierarchical_rollout_checkpoint_contract(
    contract: Mapping | None,
    policy_state_dict: Mapping,
) -> str:
    """Return the explicit rollout migration mode for a checkpoint.

    No rollout tensors are persisted at update boundaries. A checkpoint that
    predates this metadata can therefore use the action-only v0 rollout schema
    while preserving model, Adam, scheduler, and RNG state. A policy that already
    has a strategic head may never omit the contract.
    """
    if contract is not None:
        validate_hierarchical_rollout_contract(contract)
        return "current"

    strategic_prefixes = (
        "strategy_head.", "strategic_head.", "strategy_value_head.",
        "strategy_policy_head.", "strategic_policy_head.",
    )
    if any(
        isinstance(name, str) and name.startswith(strategic_prefixes)
        for name in policy_state_dict
    ):
        raise ValueError(
            "Checkpoint with strategic policy parameters is missing "
            "hierarchical_rollout_contract metadata."
        )
    return "legacy_action_only"
