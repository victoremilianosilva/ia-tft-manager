#!/usr/bin/env python3
"""Rebuild per-player .tft timelines from a Viewer session SQLite database."""
from __future__ import annotations

import argparse
from pathlib import Path

from viewer.player_logs import recover_tft_logs_from_sqlite


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session_dir", type=Path, help="Directory containing viewer_session.sqlite3")
    args = parser.parse_args()
    recovered = recover_tft_logs_from_sqlite(args.session_dir)
    print(f"Recuperados {len(recovered)} arquivos .tft a partir do SQLite:")
    for path in recovered:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
