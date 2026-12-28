"""Redact machine-local paths from published audit artifacts."""
from __future__ import annotations

import re
from pathlib import Path


_REDACTED = "<LOCAL_PATH>"
_WINDOWS_PATH = re.compile(r"(?i)(?:[a-z]:\\(?:[^\\\r\n]+\\?)+|\\\\[^\\\r\n]+\\[^\\\r\n]+(?:\\[^\\\r\n]+)*)")
_POSIX_PATH = re.compile(r"(?<![\w.])/(?:home|Users|tmp|var/tmp|private/tmp|mnt|workspace|workspaces|opt|root)/(?:[^\s\"'<>|]+)")
_USER_HOME = re.compile(r"(?i)(?:%USERPROFILE%|\$HOME|~)(?:[/\\][^\s\"'<>|]*)?")


def redact_local_paths(value: str) -> str:
    """Replace absolute Windows/POSIX and home/temp paths, preserving surrounding diagnostics."""
    if not isinstance(value, str):
        return value
    result = _WINDOWS_PATH.sub(_REDACTED, value)
    result = _POSIX_PATH.sub(_REDACTED, result)
    result = _USER_HOME.sub(_REDACTED, result)
    return result


def redact_path_fields(document):
    """Recursively redact path-bearing strings for publication, without mutating input."""
    if isinstance(document, dict):
        return {key: redact_path_fields(value) for key, value in document.items()}
    if isinstance(document, list):
        return [redact_path_fields(value) for value in document]
    if isinstance(document, tuple):
        return tuple(redact_path_fields(value) for value in document)
    if isinstance(document, str):
        return redact_local_paths(document)
    return document
