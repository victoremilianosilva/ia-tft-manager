"""Run the resumable primary native PPO training flow."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Ensure project-root modules (for example trainer.py) are importable when
# this entrypoint is launched as `python scripts/train_main.py` on Windows.
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
CHECKPOINT_PATH = PROJECT_ROOT / "native_ppo_checkpoint.pt"
RUNS_ROOT = PROJECT_ROOT / "training_runs"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Continua o treinamento PPO nativo a partir do checkpoint global."
    )
    parser.add_argument("--updates", type=int, default=160)
    parser.add_argument("--lobbies", type=int, default=4)
    parser.add_argument("--rollout-steps", type=int, default=128)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--ppo-epochs", type=int, default=4)
    parser.add_argument("--seed", type=int, default=42)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if min(args.updates, args.lobbies, args.rollout_steps, args.batch_size, args.ppo_epochs) <= 0:
        raise SystemExit("updates, lobbies, rollout-steps, batch-size e ppo-epochs devem ser > 0.")
    if not 0 <= args.seed <= 0xFFFFFFFF:
        raise SystemExit("seed deve estar entre 0 e 2^32-1.")

    # Stable output paths keep strict resume and run-manifest identities compatible.
    os.environ["TFT_TOTAL_UPDATES"] = str(args.updates)
    os.environ["TFT_NUM_LOBBIES"] = str(args.lobbies)
    os.environ["TFT_ROLLOUT_STEPS"] = str(args.rollout_steps)
    os.environ["TFT_PPO_BATCH_SIZE"] = str(args.batch_size)
    os.environ["TFT_PPO_EPOCHS"] = str(args.ppo_epochs)
    os.environ["TFT_TRAIN_SEED"] = str(args.seed)
    os.environ["TFT_CHECKPOINT_PATH"] = str(CHECKPOINT_PATH)
    os.environ["TFT_TRAIN_LOG_DIR"] = str(PROJECT_ROOT / "tft_logs" / "native_ppo")
    os.environ["TFT_RUN_MANIFEST_PATH"] = str(RUNS_ROOT / "native_ppo" / "run_manifest.json")

    from trainer import Trainer

    trainer = Trainer(num_envs=args.lobbies)
    first_update = trainer.start_update
    expected_final_update = first_update + args.updates - 1
    trainer.train(total_updates=args.updates, rollout_steps=args.rollout_steps)

    if not CHECKPOINT_PATH.is_file():
        raise RuntimeError("Treino terminou sem publicar o checkpoint global.")

    import torch

    checkpoint = torch.load(CHECKPOINT_PATH, map_location="cpu", weights_only=False)
    if checkpoint.get("update") != expected_final_update:
        raise RuntimeError(
            f"Checkpoint final inesperado: {checkpoint.get('update')} != {expected_final_update}."
        )

    manifest_path = Path(os.environ["TFT_RUN_MANIFEST_PATH"])
    if not manifest_path.is_file():
        raise RuntimeError("Treino terminou sem o manifesto da linhagem PPO.")

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    backup_dir = RUNS_ROOT / f"native_training_{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=False)
    backup_checkpoint = backup_dir / "native_ppo_checkpoint.pt"
    backup_manifest = backup_dir / "run_manifest.json"
    shutil.copy2(CHECKPOINT_PATH, backup_checkpoint)
    shutil.copy2(manifest_path, backup_manifest)

    checkpoint_sha256 = hashlib.sha256(backup_checkpoint.read_bytes()).hexdigest()
    artifact = {
        "artifact_id": "tft.ppo.native-training-backup",
        "artifact_version": 1,
        "checkpoint_file": backup_checkpoint.name,
        "checkpoint_sha256": checkpoint_sha256,
        "run_manifest_file": backup_manifest.name,
        "run_manifest_sha256": hashlib.sha256(backup_manifest.read_bytes()).hexdigest(),
        "first_update": first_update,
        "final_update": expected_final_update,
        "completed_updates": args.updates,
        "global_checkpoint": str(CHECKPOINT_PATH.relative_to(PROJECT_ROOT)),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    (backup_dir / "artifact_manifest.json").write_text(
        json.dumps(artifact, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(f"Checkpoint global: {CHECKPOINT_PATH}")
    print(f"Backup da execução: {backup_dir}")
    print(f"Updates: {first_update}..{expected_final_update}")
    print(f"SHA-256: {checkpoint_sha256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
