"""The expensive reward provenance ledger is enabled only by Viewer callers."""

import os

import cpp_lobby_env
from cpp_lobby_env import CppTFTLobbyWrapper
from reward_audit import RewardAuditLedger


def test_training_wrapper_does_not_construct_reward_audit_ledger():
    wrapper = CppTFTLobbyWrapper(native_engine=object())
    assert wrapper._reward_audit_ledger is None


def test_viewer_opt_in_constructs_reward_audit_ledger():
    wrapper = CppTFTLobbyWrapper(native_engine=object(), enable_reward_audit=True)
    assert isinstance(wrapper._reward_audit_ledger, RewardAuditLedger)


def test_training_engine_ignores_globally_exported_viewer_diagnostics_marker(monkeypatch):
    seen_markers = []

    class FakeNativeEngine:
        def __init__(self, *args):
            seen_markers.append(os.environ.get("TFT_VIEWER_DIAGNOSTICS"))

        def close(self):
            pass

    monkeypatch.setattr(cpp_lobby_env, "_NativeTFTLobby", FakeNativeEngine)
    monkeypatch.setenv("TFT_VIEWER_DIAGNOSTICS", "1")
    wrapper = CppTFTLobbyWrapper()
    try:
        assert seen_markers == [None]
        # Caller environment is restored after native construction.
        assert os.environ["TFT_VIEWER_DIAGNOSTICS"] == "1"
        assert wrapper._reward_audit_ledger is None
    finally:
        wrapper.close()


def test_viewer_opt_in_scopes_diagnostics_marker_to_native_construction(monkeypatch):
    seen_markers = []

    class FakeNativeEngine:
        def __init__(self, *args):
            seen_markers.append(os.environ.get("TFT_VIEWER_DIAGNOSTICS"))

        def close(self):
            pass

    monkeypatch.setattr(cpp_lobby_env, "_NativeTFTLobby", FakeNativeEngine)
    monkeypatch.delenv("TFT_VIEWER_DIAGNOSTICS", raising=False)
    wrapper = CppTFTLobbyWrapper(enable_reward_audit=True)
    try:
        assert seen_markers == ["1"]
        assert "TFT_VIEWER_DIAGNOSTICS" not in os.environ
        assert isinstance(wrapper._reward_audit_ledger, RewardAuditLedger)
    finally:
        wrapper.close()
