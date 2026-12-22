"""Viewer-only environment setup for native Shadow diagnostics."""

from collections.abc import Mapping
import os


_VIEWER_DIAGNOSTIC_ENV_KEYS = (
    "TFT_VIEWER_DIAGNOSTICS",
    "TFT_COMPOSITION_INTELLIGENCE_ENABLED",
    "TFT_COMPOSITION_INTELLIGENCE_SHADOW",
    "TFT_COMPOSITION_DIAGNOSTICS_MODE",
)


def configure_viewer_shadow_diagnostics() -> dict[str, str | None]:
    """Enable full Shadow diagnostics only while constructing a Viewer lobby."""
    previous = {key: os.environ.get(key) for key in _VIEWER_DIAGNOSTIC_ENV_KEYS}
    os.environ["TFT_VIEWER_DIAGNOSTICS"] = "1"
    os.environ["TFT_COMPOSITION_INTELLIGENCE_ENABLED"] = "1"
    os.environ["TFT_COMPOSITION_INTELLIGENCE_SHADOW"] = "1"
    os.environ["TFT_COMPOSITION_DIAGNOSTICS_MODE"] = "debug"
    return previous


def restore_viewer_shadow_diagnostics(previous: Mapping[str, str | None]) -> None:
    """Prevent Viewer-only flags leaking into later training engines in this process."""
    for key in _VIEWER_DIAGNOSTIC_ENV_KEYS:
        value = previous.get(key)
        if value is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = value
