"""Viewer must enable Shadow engine diagnostics before native engine construction."""

from viewer.session import _configure_viewer_shadow_diagnostics


def test_viewer_forces_shadow_engine_diagnostics(monkeypatch):
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_ENABLED", "0")
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "0")
    monkeypatch.setenv("TFT_COMPOSITION_DIAGNOSTICS_MODE", "off")

    _configure_viewer_shadow_diagnostics()

    assert __import__("os").environ["TFT_COMPOSITION_INTELLIGENCE_ENABLED"] == "1"
    assert __import__("os").environ["TFT_COMPOSITION_INTELLIGENCE_SHADOW"] == "1"
    assert __import__("os").environ["TFT_COMPOSITION_DIAGNOSTICS_MODE"] == "debug"
