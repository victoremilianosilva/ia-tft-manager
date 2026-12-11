"""The expensive reward provenance ledger is enabled only by Viewer callers."""

from cpp_lobby_env import CppTFTLobbyWrapper
from reward_audit import RewardAuditLedger


def test_training_wrapper_does_not_construct_reward_audit_ledger():
    wrapper = CppTFTLobbyWrapper(native_engine=object())
    assert wrapper._reward_audit_ledger is None


def test_viewer_opt_in_constructs_reward_audit_ledger():
    wrapper = CppTFTLobbyWrapper(native_engine=object(), enable_reward_audit=True)
    assert isinstance(wrapper._reward_audit_ledger, RewardAuditLedger)
