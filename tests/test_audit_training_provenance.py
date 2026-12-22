import hashlib
import json

from viewer.audit_training_provenance import audit_training_provenance


def _write_run_manifest(path):
    identity = {"manifest_id": "tft.test.run", "seed": 7}
    manifest = {
        **identity,
        "created_at": "2026-12-21T00:00:00+00:00",
        "identity_sha256": hashlib.sha256(
            json.dumps(identity, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        ).hexdigest(),
    }
    manifest["manifest_sha256"] = hashlib.sha256(
        json.dumps(manifest, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    path.write_text(json.dumps(manifest), encoding="utf-8")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_training_artifact_chain_is_bound_to_session_checkpoint(tmp_path):
    run_dir = tmp_path / "training"
    run_dir.mkdir()
    checkpoint = run_dir / "checkpoint.pt"
    checkpoint.write_bytes(b"checkpoint-bytes")
    checkpoint_sha = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    run_manifest = run_dir / "run_manifest.json"
    run_sha = _write_run_manifest(run_manifest)
    (run_dir / "artifact_manifest.json").write_text(json.dumps({
        "artifact_id": "tft.ppo.native-training-backup",
        "artifact_version": 1,
        "checkpoint_file": "checkpoint.pt",
        "checkpoint_sha256": checkpoint_sha,
        "global_checkpoint": "checkpoint.pt",
        "run_manifest_file": "run_manifest.json",
        "run_manifest_sha256": run_sha,
    }), encoding="utf-8")

    result = audit_training_provenance(
        {"checkpoint_path": str(checkpoint), "checkpoint_sha256": checkpoint_sha},
        repository_root=tmp_path,
        session_root=tmp_path / "session",
    )

    assert result["status"] == "manifest_chain_consistent"
    assert result["errors"] == []


def test_global_session_checkpoint_resolves_to_matching_training_backup(tmp_path):
    training_dir = tmp_path / "training_runs" / "native_training_test"
    training_dir.mkdir(parents=True)
    global_checkpoint = tmp_path / "native_ppo_checkpoint.pt"
    backup_checkpoint = training_dir / "native_ppo_checkpoint.pt"
    payload = b"same-training-checkpoint"
    global_checkpoint.write_bytes(payload)
    backup_checkpoint.write_bytes(payload)
    checkpoint_sha = hashlib.sha256(payload).hexdigest()
    run_manifest = training_dir / "run_manifest.json"
    run_sha = _write_run_manifest(run_manifest)
    (training_dir / "artifact_manifest.json").write_text(json.dumps({
        "artifact_id": "tft.ppo.native-training-backup",
        "artifact_version": 1,
        "checkpoint_file": backup_checkpoint.name,
        "checkpoint_sha256": checkpoint_sha,
        "run_manifest_file": run_manifest.name,
        "run_manifest_sha256": run_sha,
        "global_checkpoint": global_checkpoint.name,
    }), encoding="utf-8")

    result = audit_training_provenance(
        {"checkpoint_path": str(global_checkpoint), "checkpoint_sha256": checkpoint_sha},
        repository_root=tmp_path,
        session_root=tmp_path / "viewer_session",
        verify_checkpoint_hash=True,
    )

    assert result["status"] == "manifest_chain_consistent"
    assert result["artifact_manifest"] == str(training_dir / "artifact_manifest.json")
    assert result["checkpoint_hash_verified"] is True
    assert result["errors"] == []


def test_training_provenance_rejects_checkpoint_manifest_mismatch(tmp_path):
    run_dir = tmp_path / "training"
    run_dir.mkdir()
    checkpoint = run_dir / "checkpoint.pt"
    checkpoint.write_bytes(b"checkpoint-bytes")
    run_manifest = run_dir / "run_manifest.json"
    run_sha = _write_run_manifest(run_manifest)
    (run_dir / "artifact_manifest.json").write_text(json.dumps({
        "artifact_id": "tft.ppo.native-training-backup",
        "artifact_version": 1,
        "checkpoint_file": "checkpoint.pt",
        "checkpoint_sha256": "0" * 64,
        "global_checkpoint": "checkpoint.pt",
        "run_manifest_file": "run_manifest.json",
        "run_manifest_sha256": run_sha,
    }), encoding="utf-8")

    result = audit_training_provenance(
        {"checkpoint_path": str(checkpoint), "checkpoint_sha256": "1" * 64},
        repository_root=tmp_path,
        session_root=tmp_path / "session",
    )

    assert result["status"] == "invalid"
    assert any("checkpoint_sha256" in error for error in result["errors"])


def test_missing_session_checkpoint_reference_is_not_reported_as_verified(tmp_path):
    result = audit_training_provenance(
        {}, repository_root=tmp_path, session_root=tmp_path / "session"
    )
    assert result["status"] == "not_linked"
