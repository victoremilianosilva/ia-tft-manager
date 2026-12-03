#!/usr/bin/env python3
"""Validate that every source artifact in a Viewer session manifest is in a Git tree."""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from viewer.partitioned_artifacts import (\n    session_artifact_publication_integrity,\n    validate_session_artifact_publication,\n)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session_dir", type=Path)
    parser.add_argument("--ref", default="HEAD", help="Git ref/commit to validate (default: HEAD)")
    args = parser.parse_args()

    session_dir = args.session_dir.expanduser().resolve()
    try:
        relative_session = session_dir.relative_to(REPO_ROOT)
    except ValueError:
        parser.error("A sessão precisa estar dentro do repositório.")
    if relative_session.parts[:2] != ("viewer", "sessions"):
        parser.error("A sessão precisa estar dentro de viewer/sessions.")

    manifest_path = session_dir / "viewer_artifacts.manifest.json"
    if not manifest_path.is_file():
        parser.error(f"Manifesto da sessão não encontrado: {manifest_path}")

    tree = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", args.ref, "--", "viewer/sessions"],
        cwd=REPO_ROOT, check=True, capture_output=True, text=True,
    )
    prefix = relative_session.parent.as_posix() + "/"
    tracked = {
        line.strip()[len(prefix):]
        for line in tree.stdout.splitlines()
        if line.strip().startswith(prefix)
    }
    try:
        expected = session_artifact_publication_integrity(manifest_path)
        tracked_integrity = {}
        for relative_path in expected:
            git_path = relative_session.parent.as_posix() + "/" + relative_path
            blob = subprocess.run(
                ["git", "show", f"{args.ref}:{git_path}"],
                cwd=REPO_ROOT, check=True, capture_output=True,
            ).stdout
            tracked_integrity[relative_path] = {
                "size_bytes": len(blob),
                "sha256": hashlib.sha256(blob).hexdigest(),
            }
        result = validate_session_artifact_publication(
            manifest_path, tracked, tracked_integrity
        )
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1

    print(
        "Sessão reproduzível no Git: "
        f"{result['tracked_path_count']}/{result['expected_path_count']} arquivos "
        f"e hashes verificados em {args.ref}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
