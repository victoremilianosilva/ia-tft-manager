import json
import subprocess
import sqlite3
import threading
from pathlib import Path

import pytest

import viewer.partitioned_artifacts as partitioned_artifacts
from viewer.composition_diagnostics import iter_diagnostic_jsonl
from viewer.strategic_direction_pivot_audit import iter_direction_pivot_jsonl

from scripts.audit_viewer_match import (
    _active_entries_before_elimination,
    audit_text,
    load_action_evaluator_context_records,
)

from viewer.partitioned_artifacts import (
    PartitionedJsonlWriter,
    finalize_partitioned_raw_jsonl,
    read_partitioned_raw_jsonl,
    iter_partitioned_raw_jsonl_lines,
    read_partitioned_jsonl,
    read_partitioned_text,
    read_partitioned_json_document,
    write_partitioned_json_document,
    find_orphaned_json_document_parts,
    find_orphaned_partition_files,
    find_orphaned_jsonl_parts,
    read_last_partitioned_jsonl_record,
    iter_partitioned_jsonl,
    recover_partitioned_jsonl,
    write_session_artifact_manifest,
    validate_session_artifact_manifest,
    validate_session_artifact_publication,
    session_artifact_publication_paths,
    session_artifact_publication_integrity,
    write_partitioned_text,
)


def test_large_tft_is_split_between_complete_records_and_round_trips(tmp_path):
    base = tmp_path / "player_1_log.tft"
    header = "TFT AI LOG\nPartida: unicode-ç\n"
    records = [
        (index, json.dumps({"sequence": index, "payload": "á" * 700}, ensure_ascii=False) + "\n")
        for index in range(1, 9)
    ]

    manifest = write_partitioned_text(
        base, header, records, max_bytes=1024, max_records=3,
        metadata={"match_id": "unicode-ç", "player_id": 0},
    )

    assert manifest["record_count"] == len(records)
    assert len(manifest["parts"]) > 1
    assert base.read_text(encoding="utf-8").startswith("TFT PLAYER LOG — PARTITIONED")
    reconstructed = read_partitioned_text(base)
    assert reconstructed == header + "".join(record for _, record in records)
    assert all(part["record_count"] <= 3 for part in manifest["parts"])
    assert all(part["size_bytes"] <= 1024 or part["oversized_record"] for part in manifest["parts"])

    first_part_names = [part["path"] for part in manifest["parts"]]
    repeated = write_partitioned_text(
        base, header, records, max_bytes=1024, max_records=3,
        metadata={"match_id": "unicode-ç", "player_id": 0},
    )
    assert [part["path"] for part in repeated["parts"]] == first_part_names



def test_tft_partition_round_trip_preserves_blank_records_and_original_sequence_order(tmp_path):
    base = tmp_path / "player_1_log.tft"
    header = "TFT LOG\n"
    records = [
        (3, "first-" + "x" * 600),
        (1, ""),
        (2, "last-" + "y" * 600),
    ]
    manifest = write_partitioned_text(
        base, header, records, max_bytes=1024, max_records=2,
    )

    assert read_partitioned_text(base) == (
        header + "first-" + "x" * 600 + "\n\n" + "last-" + "y" * 600 + "\n"
    )
    assert manifest["record_count"] == 3
    assert manifest["parts"][0]["first_sequence"] == 3
    assert manifest["parts"][0]["last_sequence"] == 1
    assert manifest["sequence_validation"]["out_of_order_count"] == 1

def test_small_tft_keeps_legacy_single_file_format(tmp_path):
    base = tmp_path / "player_1_log.tft"
    expected = "header\none\ntwo\n"
    manifest = write_partitioned_text(
        base, "header\n", [(1, "one\n"), (2, "two\n")],
        max_bytes=1024, max_records=10,
    )
    assert manifest["partitioned"] is False
    assert base.read_text(encoding="utf-8") == expected
    assert not (tmp_path / "player_1_log.tft.manifest.json").exists()
    assert read_partitioned_text(base) == expected


def test_tft_manifest_detects_corrupted_part(tmp_path):
    base = tmp_path / "player_1_log.tft"
    manifest = write_partitioned_text(
        base, "header\n", [(1, "x" * 1200 + "\n")], max_bytes=1024,
    )
    part = tmp_path / manifest["parts"][0]["path"]
    part.write_text("corrupted", encoding="utf-8")
    with pytest.raises(ValueError, match="Tamanho|SHA-256"):
        read_partitioned_text(base, verify=True)


def test_partitioned_jsonl_rotates_and_round_trips_without_loss(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(
        base, max_bytes=1500, max_records=2,
        metadata={"match_id": "match-1"},
    )
    expected = [
        {"decision_sequence": index, "player_id": index % 8, "unicode": "ação-🙂" + "x" * 400, "precise": 1.2345678901234567, "nested": {"array": [1, 2, {"ok": True}]}}
        for index in range(1, 7)
    ]
    for record in expected:
        writer.append(record)
    writer.close()

    manifest_path = tmp_path / "decision_context.manifest.json"
    actual = read_partitioned_jsonl(manifest_path)
    assert actual == expected
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["complete"] is True
    assert manifest["record_count"] == len(expected)
    assert len(manifest["parts"]) == 3
    assert all(part["record_count"] <= 2 for part in manifest["parts"])


def test_jsonl_manifest_detects_missing_or_corrupted_part(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=1024)
    writer.append({"decision_sequence": 1, "value": "kept"})
    writer.close()
    manifest = json.loads((tmp_path / "decision_context.manifest.json").read_text(encoding="utf-8"))
    (tmp_path / manifest["parts"][0]["path"]).unlink()
    with pytest.raises(FileNotFoundError):
        read_partitioned_jsonl(tmp_path / "decision_context.manifest.json")


def test_player_log_writer_keeps_one_unpartitioned_tft_and_sqlite_events(tmp_path):
    from viewer.player_logs import PlayerJsonLogWriter

    catalog = tmp_path / "catalog.json"
    catalog.write_text("[]", encoding="utf-8")
    output = tmp_path / "match"
    from viewer.sqlite_store import ViewerSQLiteStore
    store = ViewerSQLiteStore(output / "viewer_session.sqlite3", match_id="match-partition-test")
    writer = PlayerJsonLogWriter(
        output,
        match_id="match-partition-test",
        checkpoint_sha256="a" * 64,
        seed=7,
        deterministic=True,
        catalog_path=catalog,
        initial_snapshot={},
        max_tft_bytes=1024,
        max_tft_records=2,
        max_json_bytes=1024,
        max_json_records=2,
        sqlite_store=store,
    )
    timestamp, timestamp_iso = writer._timestamp()
    for index in range(5):
        writer._append_entry(
            0, timestamp=timestamp, timestamp_iso=timestamp_iso,
            step=index, round_number=1, stage=1, round_in_stage=1,
            event_type="test_event", text=f"event-{index}-" + ("x" * 500),
            tag="test", data={"index": index},
        )
    writer.close()
    store.close()

    base = output / "player_1_log.tft"
    reconstructed = read_partitioned_text(base)
    assert "event-0-" in reconstructed and "event-4-" in reconstructed
    assert not (output / "player_1_log.tft.manifest.json").exists()
    assert not list(output.glob("player_*_log.json"))
    assert not list(output.glob("*.jsonl"))
    assert not list(output.glob("*.part-*"))
    with sqlite3.connect(output / "viewer_session.sqlite3") as connection:
        assert connection.execute(
            "SELECT COUNT(*) FROM player_events WHERE player_id = 0"
        ).fetchone()[0] == 6


def test_consolidated_quality_audit_preserves_sources_and_excludes_old_comparisons():
    from scripts.audit_viewer_match import build_consolidated_quality_audit

    documents = {
        "audit_report_geral.md": "# Resumo\n\nConteúdo geral preservado.\n",
        "audit_economia.md": "# Economia\n\nEvidência econômica integral.\n",
        "audit_composition_vs_ppo.md": "# Comparação antiga\n\nNão deve ser relatório principal.\n",
        "audit_divergencias.md": "# Divergências antigas\n\nNão deve ser relatório principal.\n",
        "audit_integrado.md": "# Comparação integrada\n\nNão deve ser relatório principal.\n",
    }
    result = build_consolidated_quality_audit(documents, max_chapter_chars=1024)
    index = result["audit_qualidade_partida.md"]
    chapters = "\n".join(value for key, value in result.items() if key.endswith(".md") and key != "audit_qualidade_partida.md")
    assert "Auditoria de qualidade da partida" in index
    assert "Conteúdo geral preservado." in chapters
    assert "Evidência econômica integral." in chapters
    assert "Comparação antiga" not in chapters
    assert "Comparação integrada" not in chapters
    assert "Divergências antigas" not in chapters


def test_decision_context_audit_verifies_and_summarizes_partitioned_context(tmp_path):
    from scripts.audit_viewer_match import build_decision_context_audit

    writer = PartitionedJsonlWriter(
        tmp_path / "decision_context.jsonl",
        max_bytes=1024,
        metadata={"match_id": "match-a"},
    )
    writer.append({
        "schema_version": 1,
        "player_id": 0,
        "player_decision_sequence": 1,
        "native_provenance": {"producer": "native", "source_namespace": "engine"},
        "policy_input": {
            "observation": [[0.0, 1.0]],
            "action_masks": {"type_mask": [[True, False]]},
            "semantic_state": {"hashes": ["abc"]},
        },
    })
    writer.close()

    metrics, markdown = build_decision_context_audit(tmp_path)
    assert metrics["record_count"] == 1
    assert metrics["integrity_verified"] is True
    assert metrics["players"]["0"]["decision_count"] == 1
    assert metrics["future_projection_status_counts"]["not_provided"] == 1
    assert "Contexto exato entregue à IA" in markdown
    assert "Projeções futuras not_provided: 1" in markdown


def test_tft_orphaned_generation_is_detectable_without_invalidating_committed_parts(tmp_path):
    base = tmp_path / "player_1_log.tft"
    first = write_partitioned_text(
        base, "header\n", [(1, "first-" + "x" * 1200 + "\n")], max_bytes=1024,
    )
    orphan = tmp_path / "player_1_log.g999999.part-000001.tft"
    orphan.write_text("interrupted generation", encoding="utf-8")
    assert find_orphaned_partition_files(base) == [orphan.name]
    assert "first-" in read_partitioned_text(base)
    assert first["generation"] == 1
    assert first["sequence_validation"]["gap_count"] == 0


def test_decision_context_tail_reader_and_orphan_detection(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=1500, max_records=2)
    writer.append({"player_id": 0, "decision_sequence": 10, "player_decision_sequence": 1, "value": "first"})
    writer.append({"player_id": 1, "decision_sequence": 11, "player_decision_sequence": 1, "value": "other"})
    writer.append({"player_id": 0, "decision_sequence": 12, "player_decision_sequence": 2, "value": "latest"})
    writer.close()

    manifest = tmp_path / "decision_context.manifest.json"
    sequence_validation = json.loads(manifest.read_text(encoding="utf-8"))["sequence_validation"]
    assert sequence_validation == {
        "0": {"sequence_count": 2, "duplicate_count": 0, "out_of_order_count": 0, "gap_count": 0},
        "1": {"sequence_count": 1, "duplicate_count": 0, "out_of_order_count": 0, "gap_count": 0},
    }
    assert base.is_file()
    assert read_last_partitioned_jsonl_record(manifest, player_id=0)["value"] == "latest"
    orphan = tmp_path / "decision_context.part-999999.jsonl"
    orphan.write_text('{"orphan":true}\n', encoding="utf-8")
    assert find_orphaned_jsonl_parts(manifest) == [orphan.name]


def test_jsonl_recovery_restores_committed_tail_and_orphaned_next_part(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=1024, max_records=10)
    writer.append({"player_id": 0, "decision_sequence": 1, "value": "committed"})
    writer.close()

    manifest_path = tmp_path / "decision_context.manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    first_part = tmp_path / manifest["parts"][0]["path"]
    with first_part.open("ab") as stream:
        stream.write(json.dumps({
            "player_id": 0, "decision_sequence": 2, "value": "tail"
        }).encode("utf-8") + b"\n")

    orphan = tmp_path / "decision_context.part-000002.jsonl"
    orphan.write_bytes(json.dumps({
        "player_id": 1, "decision_sequence": 1, "value": "orphan"
    }).encode("utf-8") + b"\n" + b'{"partial":')

    recovered = recover_partitioned_jsonl(manifest_path)
    assert recovered["recovered_record_count"] == 2
    assert recovered["complete"] is False
    assert read_partitioned_jsonl(manifest_path) == [
        {"player_id": 0, "decision_sequence": 1, "value": "committed"},
        {"player_id": 0, "decision_sequence": 2, "value": "tail"},
        {"player_id": 1, "decision_sequence": 1, "value": "orphan"},
    ]
    assert orphan.with_name(orphan.name + ".incomplete-tail").read_bytes() == b'{"partial":'


def test_structured_player_json_is_partitioned_and_round_trips_exactly(tmp_path):
    base = tmp_path / "player_1_log.json"
    document = {
        "schema_version": 2,
        "log_format": "tft_player_log",
        "match_id": "match-json",
        "player_id": 0,
        "entries": [
            {
                "sequence_id": index,
                "text": "ação-🙂-" + "x" * 1200,
                "payload": {
                    "float": 1.2345678901234567,
                    "items": [1, 2, {"ok": True}],
                    "large_array": list(range(4096)),
                },
            }
            for index in range(1, 9)
        ],
    }
    manifest = write_partitioned_json_document(
        base, document, max_bytes=1024, max_records=3,
    )
    assert manifest["entry_count"] == len(document["entries"])
    assert len(manifest["parts"]) > 1
    assert any(part["oversized_record"] for part in manifest["parts"])
    pointer = json.loads(base.read_text(encoding="utf-8"))
    assert pointer["log_format"] == "tft_player_log_partitioned"
    assert read_partitioned_json_document(base) == document
    assert all(part["size_bytes"] <= 1024 or part["oversized_record"] for part in manifest["parts"])
    assert manifest["sequence_validation"] == {
        "duplicate_count": 0, "out_of_order_count": 0, "gap_count": 0,
    }
    sequence_parts = [part for part in manifest["parts"] if part["entry_count"]]
    assert sequence_parts[0]["first_sequence"] == 1
    assert sequence_parts[-1]["last_sequence"] == 8

    first_part_names = [part["path"] for part in manifest["parts"]]
    repeated = write_partitioned_json_document(
        base, document, max_bytes=1024, max_records=3,
    )
    assert [part["path"] for part in repeated["parts"]] == first_part_names



def test_player_json_partition_manifest_tracks_sequence_anomalies(tmp_path):
    base = tmp_path / "player_1_log.json"
    document = {
        "schema_version": 2,
        "entries": [
            {"sequence_id": sequence, "payload": "x" * 40}
            for sequence in (1, 3, 3, 2, 5)
        ],
    }
    manifest = write_partitioned_json_document(
        base, document, max_bytes=1024, max_records=2,
    )
    assert manifest["sequence_validation"] == {
        "duplicate_count": 1,
        "out_of_order_count": 1,
        "gap_count": 1,
    }
    assert read_partitioned_json_document(base) == document


def test_player_partition_readers_reject_reordered_or_missing_parts(tmp_path):
    tft = tmp_path / "player_1_log.tft"
    tft_manifest = write_partitioned_text(
        tft, "header\n",
        [(index, "record-" + str(index) + "-" + "x" * 1200) for index in range(1, 4)],
        max_bytes=1024,
    )
    tft_manifest_path = tmp_path / "player_1_log.tft.manifest.json"
    reordered = json.loads(tft_manifest_path.read_text(encoding="utf-8"))
    reordered["parts"][0], reordered["parts"][1] = reordered["parts"][1], reordered["parts"][0]
    tft_manifest_path.write_text(json.dumps(reordered), encoding="utf-8")
    with pytest.raises(ValueError, match="fora de ordem"):
        read_partitioned_text(tft)

    player_json = tmp_path / "player_2_log.json"
    json_manifest = write_partitioned_json_document(
        player_json,
        {"schema_version": 2, "entries": [
            {"sequence_id": index, "payload": "x" * 1200}
            for index in range(1, 4)
        ]},
        max_bytes=1024,
    )
    missing_part = tmp_path / json_manifest["parts"][-1]["path"]
    missing_part.unlink()
    with pytest.raises(FileNotFoundError):
        read_partitioned_json_document(player_json)

def test_small_structured_player_json_keeps_legacy_document_format(tmp_path):
    base = tmp_path / "player_1_log.json"
    document = {"schema_version": 2, "entries": [{"sequence_id": 1, "text": "legacy"}]}
    result = write_partitioned_json_document(base, document, max_bytes=1024, max_records=10)
    assert result["partitioned"] is False
    assert json.loads(base.read_text(encoding="utf-8")) == document
    assert read_partitioned_json_document(base) == document
    assert not (tmp_path / "player_1_log.json.manifest.json").exists()


def test_structured_player_json_integrity_and_orphan_detection(tmp_path):
    base = tmp_path / "player_1_log.json"
    manifest = write_partitioned_json_document(
        base,
        {"schema_version": 2, "entries": [{"sequence_id": 1, "text": "x" * 1400}]},
        max_bytes=1024,
    )
    orphan = tmp_path / "player_1_log.g999999.part-000001.jsonl"
    orphan.write_text('{"orphan":true}\n', encoding="utf-8")
    assert find_orphaned_json_document_parts(base) == [orphan.name]
    part = tmp_path / manifest["parts"][0]["path"]
    part.write_text("corrupted", encoding="utf-8")
    with pytest.raises(ValueError, match="Integridade inválida"):
        read_partitioned_json_document(base, verify=True)


def test_partitioned_tft_pointer_without_manifest_is_not_silently_read_as_legacy(tmp_path):
    base = tmp_path / "player_1_log.tft"
    write_partitioned_text(
        base, "header\n", [(1, "x" * 1200 + "\n")], max_bytes=1024,
    )
    (tmp_path / "player_1_log.tft.manifest.json").unlink()
    with pytest.raises(ValueError, match="Manifesto obrigatório"):
        read_partitioned_text(base)


def test_root_session_manifest_indexes_and_validates_all_player_and_context_artifacts(tmp_path):
    write_partitioned_text(
        tmp_path / "player_1_log.tft",
        "TFT log\n",
        [(1, "unit-event-" + "x" * 1200 + "\n")],
        max_bytes=1024,
    )
    write_partitioned_json_document(
        tmp_path / "player_1_log.json",
        {"schema_version": 2, "match_id": "root-manifest", "player_id": 0,
         "entries": [{"sequence_id": 1, "payload": "state-" + "x" * 1200}]},
        max_bytes=1024,
    )
    context = PartitionedJsonlWriter(tmp_path / "decision_context.jsonl")
    context.append({"player_id": 0, "decision_sequence": 1, "policy_input": {"obs": [1, 2]}})
    context.close()

    root = write_session_artifact_manifest(tmp_path)
    assert root["artifact_count"] == 3
    assert root["record_count"] == 3
    validated = validate_session_artifact_manifest(tmp_path / "viewer_artifacts.manifest.json")
    assert validated["session_id"] == tmp_path.name
    assert {artifact["format"] for artifact in validated["artifacts"]} == {
        "tft_player_text", "tft_player_structured_json", "decision_context_jsonl"
    }
    assert validated["sequence_validation"]["player_1_log.tft"]["gap_count"] == 0
    assert validated["sequence_validation"]["player_1_log.json"]["gap_count"] == 0


def test_root_manifest_indexes_metadata_and_shadow_sidecars_without_rehashing_payloads(tmp_path):
    (tmp_path / "metadata.json").write_text(
        json.dumps({"match_id": "sidecar-test"}), encoding="utf-8"
    )
    (tmp_path / "composition_diagnostics.jsonl").write_text(
        '{"player_id":0,"sequence":1}\n', encoding="utf-8"
    )
    (tmp_path / "strategic_direction_pivot.jsonl").write_text(
        '{"player_id":0,"sequence":2}\n{"player_id":1,"sequence":3}\n',
        encoding="utf-8",
    )

    root = write_session_artifact_manifest(tmp_path)
    indexed = {artifact["name"]: artifact for artifact in root["artifacts"]}
    assert indexed["metadata.json"]["format"] == "viewer_session_metadata_json"
    assert indexed["composition_diagnostics.jsonl"]["record_count"] == 1
    assert indexed["strategic_direction_pivot.jsonl"]["record_count"] == 2
    assert root["record_count"] == 4

    validate_session_artifact_manifest(tmp_path / "viewer_artifacts.manifest.json")
    # Same-size content changes are not rehashed during the audit hot path.
    # Explicit publication-integrity validation remains available separately.
    (tmp_path / "composition_diagnostics.jsonl").write_text(
        '{"player_id":0,"sequence":9}\n', encoding="utf-8"
    )
    validate_session_artifact_manifest(tmp_path / "viewer_artifacts.manifest.json")


def test_root_manifest_detects_sidecar_created_after_manifest(tmp_path):
    (tmp_path / "metadata.json").write_text("{}", encoding="utf-8")
    write_session_artifact_manifest(tmp_path)
    (tmp_path / "composition_diagnostics.jsonl").write_text(
        '{"new":true}\n', encoding="utf-8"
    )
    with pytest.raises(ValueError, match="não indexados"):
        validate_session_artifact_manifest(tmp_path / "viewer_artifacts.manifest.json")


def test_publication_validator_requires_every_manifest_file_in_git_tree(tmp_path):
    (tmp_path / "metadata.json").write_text("{}", encoding="utf-8")
    (tmp_path / "composition_diagnostics.jsonl").write_text(
        '{"sequence":1}\n', encoding="utf-8"
    )
    write_session_artifact_manifest(tmp_path)
    manifest_path = tmp_path / "viewer_artifacts.manifest.json"
    expected = session_artifact_publication_paths(manifest_path)

    integrity = session_artifact_publication_integrity(manifest_path)
    result = validate_session_artifact_publication(manifest_path, expected, integrity)
    assert result["status"] == "reproducible_in_git"
    assert result["content_hashes_verified"] is True
    assert result["expected_path_count"] == len(expected)

    mismatched = dict(integrity)
    sidecar = next(item for item in mismatched if item.endswith("composition_diagnostics.jsonl"))
    mismatched[sidecar] = {"size_bytes": 0, "sha256": "0" * 64}
    with pytest.raises(ValueError, match="Conteúdo versionado diverge"):
        validate_session_artifact_publication(manifest_path, expected, mismatched)

    missing = set(expected)
    missing.remove(next(item for item in missing if item.endswith("composition_diagnostics.jsonl")))
    with pytest.raises(ValueError, match="ausentes da árvore versionada"):
        validate_session_artifact_publication(manifest_path, missing)


def test_gitignore_keeps_markdown_and_approved_raw_audit_evidence_versionable():
    repo_root = Path(__file__).resolve().parents[1]
    versionable = [
        "viewer/sessions/match-test/audit/audit_report.md",
        "viewer/sessions/match-test/audit/audit_action_evaluator_por_decisao.md",
        "viewer/sessions/match-test/player_1_log.tft",
        "viewer/sessions/match-test/audit_exports/ppo_decision_logits.jsonl",
        "artifacts/training_trace.jsonl",
        "economy_finetuning/scenarios.jsonl",
    ]
    local_only = [
        "viewer/sessions/match-test/player_1_log.json",
        "viewer/sessions/match-test/audit_report.json",
        "viewer/sessions/match-test/composition_diagnostics.jsonl",
        "viewer/sessions/match-test/strategic_direction_pivot.jsonl",
        "logs/player_1_log.json",
        "viewer/sessions/match-test/viewer_session.sqlite3",
        "viewer/sessions/match-test/viewer_session.sqlite3-wal",
        "viewer/sessions/match-test/viewer_session.sqlite3-shm",
    ]
    for relative in versionable:
        result = subprocess.run(
            ["git", "check-ignore", "--no-index", "-q", relative],
            cwd=repo_root, check=False,
        )
        assert result.returncode == 1, f"{relative} should remain versionable"
    for relative in local_only:
        result = subprocess.run(
            ["git", "check-ignore", "--no-index", "-q", relative],
            cwd=repo_root, check=False,
        )
        assert result.returncode == 0, f"{relative} should remain local/ignored"


def test_root_manifest_validation_detects_new_orphaned_partition(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=1024, max_records=1)
    writer.append({"decision_sequence": 1, "payload": "a" * 1200})
    writer.close()
    write_session_artifact_manifest(tmp_path)

    orphan = tmp_path / "decision_context.part-999999.jsonl"
    orphan.write_text('{"decision_sequence":999}\n', encoding="utf-8")
    with pytest.raises(ValueError, match="Partes extras não indexadas"):
        validate_session_artifact_manifest(tmp_path / "viewer_artifacts.manifest.json")



def test_raw_shadow_jsonl_partition_is_byte_exact_and_detects_corruption(tmp_path):
    base = tmp_path / "composition_diagnostics.jsonl"
    original = (
        '{"unicode":"ação","precise":0.1234567890123456789,"player_id":0,"sequence":2,"player_sequence":2,"round":4}\n'
        + '{"nested":{"items":[1,2,3]},"player_id":0,"sequence":3,"player_sequence":1,"round":3}\n'
        + '{"player_id":0,"sequence":4,"player_sequence":1,"round":3}\n'
        + '{"malformed": nope}\n'
        + '{"last":"without newline"}'
    ).encode("utf-8")
    base.write_bytes(original)

    manifest = finalize_partitioned_raw_jsonl(base, max_bytes=1024, max_records=1)
    assert manifest is not None
    assert len(manifest["parts"]) == 5
    assert base.read_bytes() != original  # compact pointer replaces the monolith
    assert read_partitioned_raw_jsonl(base) == original
    base.write_bytes(original)  # crash after manifest persistence, before pointer replacement
    assert finalize_partitioned_raw_jsonl(base, max_bytes=1024, max_records=1) == manifest
    assert json.loads(base.read_text(encoding="utf-8"))["log_format"] == "tft_raw_jsonl_partitioned"
    assert finalize_partitioned_raw_jsonl(base, max_bytes=1024, max_records=1) == manifest
    assert read_partitioned_raw_jsonl(base) == original
    assert manifest["source_sha256"]
    validation = manifest["sequence_validation"]
    assert validation["contract_version"] == 2
    assert validation["scope"] == "global_and_per_player"
    assert validation["global_stream"]["duplicate_count"] == 0
    assert validation["global_stream"]["out_of_order_count"] == 0
    assert validation["player_sequence_by_player"]["0"]["duplicate_count"] == 1
    assert validation["player_sequence_by_player"]["0"]["out_of_order_count"] == 1
    assert manifest["parts"][0]["first_round"] == 4

    orphan = tmp_path / "composition_diagnostics.deadbeef.part-999999.jsonl"
    orphan.write_bytes(b'{"orphan":true}\n')
    assert orphan.name in find_orphaned_jsonl_parts(base.with_name(base.name + ".manifest.json"))

    first_part = tmp_path / manifest["parts"][0]["path"]
    first_part.write_bytes(first_part.read_bytes() + b"corrupt")
# Cryptographic verification is opt-in; request it explicitly for this corruption assertion.
    with pytest.raises(ValueError, match="Integridade inválida"):
        read_partitioned_raw_jsonl(base, verify=True)



def test_atomic_write_retries_transient_windows_replace_permission_error(tmp_path, monkeypatch):
    destination = tmp_path / "decision_context.manifest.json"
    destination.write_text("previous", encoding="utf-8")
    original_replace = partitioned_artifacts.os.replace
    attempts = 0

    def replace_with_transient_lock(source, target):
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise PermissionError(5, "Access is denied", str(target))
        original_replace(source, target)

    monkeypatch.setattr(partitioned_artifacts.os, "replace", replace_with_transient_lock)
    monkeypatch.setattr(partitioned_artifacts.time, "sleep", lambda _: None)

    partitioned_artifacts._atomic_write(destination, b'{"record_count":3}')

    assert attempts == 3
    assert destination.read_bytes() == b'{"record_count":3}'
    assert list(tmp_path.glob(".decision_context.manifest.json.*.tmp")) == []


def test_atomic_write_preserves_previous_manifest_after_persistent_replace_lock(
    tmp_path, monkeypatch
):
    destination = tmp_path / "decision_context.manifest.json"
    destination.write_text("previous", encoding="utf-8")

    def replace_with_persistent_lock(source, target):
        raise PermissionError(5, "Access is denied", str(target))

    monkeypatch.setattr(partitioned_artifacts.os, "replace", replace_with_persistent_lock)
    monkeypatch.setattr(partitioned_artifacts.time, "sleep", lambda _: None)

    with pytest.raises(PermissionError):
        partitioned_artifacts._atomic_write(destination, b'{"record_count":3}')

    assert destination.read_text(encoding="utf-8") == "previous"
    assert list(tmp_path.glob(".decision_context.manifest.json.*.tmp")) == []



def test_partitioned_jsonl_reader_streams_without_reading_part_bytes(tmp_path, monkeypatch):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=32 * 1024, max_records=100)
    expected_count = 2400
    for index in range(expected_count):
        player = index % 8
        sequence = index // 8 + 1
        writer.append({
            "player_id": player,
            "player_decision_sequence": sequence,
            "decision_sequence": index + 1,
            "payload": "x" * 256,
        })
    writer.close()
    manifest = tmp_path / "decision_context.manifest.json"

    def forbidden_read_bytes(self):
        raise AssertionError(f"partition reader attempted to materialize {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    count = 0
    for record in iter_partitioned_jsonl(manifest, verify=True):
        assert record["payload"] == "x" * 256
        count += 1

    assert count == expected_count


def test_disk_backed_sequence_validation_matches_reference(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=1024, max_records=2)
    records = [
        {"player_id": 0, "player_decision_sequence": 1},
        {"player_id": 0, "player_decision_sequence": 4},
        {"player_id": 0, "player_decision_sequence": 2},
        {"player_id": 0, "player_decision_sequence": 4},
        {"player_id": 1, "player_decision_sequence": 2},
        {"player_id": 1, "player_decision_sequence": 4},
    ]
    for record in records:
        writer.append(record)
    writer.close()

    manifest = json.loads(
        (tmp_path / "decision_context.manifest.json").read_text(encoding="utf-8")
    )
    observed = list(iter_partitioned_jsonl(
        tmp_path / "decision_context.manifest.json", verify=True
    ))

    assert len(observed) == len(records)
    assert manifest["sequence_validation"] == {
        "0": {"sequence_count": 4, "duplicate_count": 1, "out_of_order_count": 1, "gap_count": 1},
        "1": {"sequence_count": 2, "duplicate_count": 0, "out_of_order_count": 0, "gap_count": 1},
    }



def test_partitioned_player_json_reader_streams_parts_without_read_bytes(tmp_path, monkeypatch):
    base = tmp_path / "player_1_log.json"
    document = {
        "match_id": "streaming-player-json",
        "player_id": 0,
        "entries": [
            {"step": index, "decision_sequence": index, "payload": "y" * 128}
            for index in range(1, 1501)
        ],
    }
    write_partitioned_json_document(base, document, max_bytes=16 * 1024)

    def forbidden_read_bytes(self):
        raise AssertionError(f"player log reader attempted to materialize {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    loaded = read_partitioned_json_document(base)

    assert loaded == document




def test_disk_backed_entry_slice_reads_only_the_requested_range(tmp_path, monkeypatch):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    entries = DiskBackedJsonEntries()
    expected = [{"sequence_id": index, "step": index} for index in range(100)]
    entries.extend(expected)

    def forbidden_iteration(_self):
        raise AssertionError("slice must not iterate/materialize the full disk-backed store")

    monkeypatch.setattr(DiskBackedJsonEntries, "__iter__", forbidden_iteration)
    assert entries[20:23] == expected[20:23]
    assert entries[-2:] == expected[-2:]
    entries.close()


def test_disk_backed_iter_sorted_uses_order_index_without_temporary_sort():
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    entries = DiskBackedJsonEntries()
    try:
        entries.extend([
            {"sequence_id": 3, "step": 1, "value": "third"},
            {"sequence_id": 1, "step": 2, "value": "first"},
            {"sequence_id": 2, "step": 1, "value": "second"},
        ])

        plan = entries._connection.execute(
            "EXPLAIN QUERY PLAN "
            "SELECT payload FROM entries ORDER BY sequence_key, step_key, ordinal"
        ).fetchall()
        plan_text = " ".join(str(row[3]) for row in plan).upper()

        assert "ENTRIES_SEQUENCE_ORDER" in plan_text
        assert "TEMP B-TREE" not in plan_text
        assert [item["value"] for item in entries.iter_sorted()] == [
            "first", "second", "third",
        ]
    finally:
        entries.close()


def test_disk_backed_entries_close_all_releases_every_temporary_database(tmp_path):
    from viewer.partitioned_artifacts import (
        DiskBackedJsonEntries, close_all_temporary_audit_stores,
        connect_temporary_sqlite,
    )

    first = DiskBackedJsonEntries()
    second = DiskBackedJsonEntries()
    first_path = Path(first._temporary.name)
    second_path = Path(second._temporary.name)
    first.append({"sequence_id": 1, "value": "first"})
    second.append({"sequence_id": 2, "value": "second"})
    raw_connection = connect_temporary_sqlite()
    raw_connection.execute("CREATE TABLE temporary_probe (value INTEGER)")

    close_all_temporary_audit_stores()

    assert not first_path.exists()
    assert not second_path.exists()
    first.close()
    second.close()
    with pytest.raises(sqlite3.ProgrammingError):
        first.append({"sequence_id": 3})
    with pytest.raises(sqlite3.ProgrammingError):
        raw_connection.execute("SELECT 1")


def test_disk_backed_entries_context_manager_releases_sqlite_before_directory(tmp_path):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    with DiskBackedJsonEntries() as entries:
        temporary_path = Path(entries._temporary.name)
        entries.append({"sequence_id": 1, "value": "managed"})
        assert list(entries) == [{"sequence_id": 1, "value": "managed"}]

    assert not temporary_path.exists()


def test_legacy_text_audit_keeps_unbounded_evidence_disk_backed(tmp_path):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    path = tmp_path / "player_1_log.tft"
    lines = []
    for index in range(300):
        lines.append(
            f"[00:00:{index % 60:02d}] COMPROU: unidade-{index} Custo 1 | Rew: 0.1"
        )
        lines.append(
            "GOLD: 20 | renda base +5 | juros +2 | sequência +1 | vitória +0"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    report = {"players_seen": set(), "log_files": [], "issues": [], "decision_timeline": DiskBackedJsonEntries()}

    audit_text(path, report)

    metrics = report["text_log_metrics"]["Jogador 1"]
    assert metrics["actions"] == 300
    assert metrics["mean_reward"] == 0.1
    assert isinstance(metrics["gold_observations"], DiskBackedJsonEntries)
    assert isinstance(metrics["rounds"], DiskBackedJsonEntries)
    assert isinstance(metrics["timeline"], DiskBackedJsonEntries)
    assert len(metrics["timeline"]) == 300
    assert "action_rewards" not in metrics
    assert len(report["decision_timeline"]) == 300
    assert list(report["decision_timeline"])[-1]["raw_action"].startswith("COMPROU:")
    report["decision_timeline"].close()
    metrics["timeline"].close()
    metrics["gold_observations"].close()
    metrics["rounds"].close()
    metrics["composition_change_events"].close()


def test_legacy_player_json_entries_are_streamed_to_disk_backed_storage(tmp_path, monkeypatch):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    base = tmp_path / "player_1_log.json"
    expected_entries = [
        {"sequence_id": index, "payload": "x" * 256, "nested": {"index": index}}
        for index in range(500)
    ]
    document = {"schema_version": 2, "player_number": 1, "entries": expected_entries}
    base.write_text(json.dumps(document), encoding="utf-8")

    original_read_text = Path.read_text

    def guarded_read_text(path, *args, **kwargs):
        if path == base:
            raise AssertionError("legacy player document must not be materialized with read_text")
        return original_read_text(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", guarded_read_text)
    loaded = read_partitioned_json_document(base)

    assert isinstance(loaded["entries"], DiskBackedJsonEntries)
    assert loaded["player_number"] == 1
    assert len(loaded["entries"]) == len(expected_entries)
    assert list(loaded["entries"]) == expected_entries
    loaded["entries"].close()


def test_partitioned_player_json_entries_are_disk_backed_and_replayable(tmp_path):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    base = tmp_path / "player_1_log.json"
    document = {
        "match_id": "disk-backed-player-json",
        "player_id": 0,
        "entries": [
            {"step": index, "sequence_id": index, "payload": {"large": "z" * 64}}
            for index in range(1, 501)
        ],
    }
    write_partitioned_json_document(base, document, max_bytes=4096)
    loaded = read_partitioned_json_document(base)
    entries = loaded["entries"]

    assert isinstance(entries, DiskBackedJsonEntries)
    assert len(entries) == 500
    assert list(entries) == document["entries"]
    assert list(entries.iter_sorted()) == document["entries"]
    entries.close()



def test_disk_backed_entries_preserve_integer_order_above_float_precision():
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    entries = DiskBackedJsonEntries()
    first = 2**53
    entries.append({"sequence_id": first + 1, "step": 0, "value": "later"})
    entries.append({"sequence_id": first, "step": 0, "value": "earlier"})

    assert [entry["value"] for entry in entries.iter_sorted()] == ["earlier", "later"]
    entries.close()


def test_disk_backed_active_filter_preserves_sorted_elimination_boundary():
    entries = partitioned_artifacts.DiskBackedJsonEntries()
    entries.append({
        "sequence_id": 2, "step": 2, "event_type": "action",
        "payload": {"state_before": {"alive": True}, "state_after": {"alive": False}},
    })
    entries.append({
        "sequence_id": 1, "step": 1, "event_type": "action",
        "payload": {"state_before": {"alive": True}, "state_after": {"alive": True}},
    })
    entries.append({
        "sequence_id": 3, "step": 3, "event_type": "action",
        "payload": {"state_before": {"alive": True}, "state_after": {"alive": True}},
    })

    active, ignored = _active_entries_before_elimination(entries, compact_in_place=True)

    assert ignored == 1
    assert [entry["sequence_id"] for entry in active] == [1, 2]
    active.close()


def test_evaluator_context_loader_is_replayable_without_materializing_records(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=2)
    for index in range(7):
        writer.append({
            "record_type": "policy_decision_context",
            "player_id": index % 2,
            "player_decision_sequence": index + 1,
            "policy_input": {"observation": [index]},
        })
    writer.append({"record_type": "unrelated_event", "value": True})
    writer.close()

    contexts = load_action_evaluator_context_records(tmp_path)

    assert len(contexts) == 7
    assert [record["player_decision_sequence"] for record in contexts] == list(range(1, 8))
    assert [record["player_decision_sequence"] for record in contexts] == list(range(1, 8))


def test_session_manifest_hashes_plain_sidecars_without_reading_whole_file(tmp_path, monkeypatch):
    import hashlib
    import json

    from viewer.partitioned_artifacts import write_session_artifact_manifest

    sidecar = tmp_path / "composition_diagnostics.jsonl"
    payload = (b'{"diagnostics":{}}\n' * 8192)
    sidecar.write_bytes(payload)
    player_log = tmp_path / "player_1_log.tft"
    player_payload = b"legacy player log payload\n" * 4096
    player_log.write_bytes(player_payload)
    (tmp_path / "metadata.json").write_text(
        json.dumps({"match_id": "streaming-manifest-test"}), encoding="utf-8"
    )

    def forbidden_read_bytes(self):
        raise AssertionError(f"whole-file read is forbidden: {self}")

    original_read_text = Path.read_text

    def forbidden_sidecar_read_text(self, *args, **kwargs):
        if self == sidecar:
            raise AssertionError(f"sidecar must be inspected with a bounded prefix: {self}")
        return original_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    monkeypatch.setattr(Path, "read_text", forbidden_sidecar_read_text)
    manifest = write_session_artifact_manifest(tmp_path)

    artifact = next(item for item in manifest["artifacts"] if item["name"] == sidecar.name)
    assert artifact["size_bytes"] == len(payload)
    assert artifact["sha256"] == hashlib.sha256(payload).hexdigest()
    assert artifact["record_count"] == 8192

    player_artifact = next(item for item in manifest["artifacts"] if item["name"] == player_log.name)
    assert player_artifact["size_bytes"] == len(player_payload)
    assert player_artifact["sha256"] == hashlib.sha256(player_payload).hexdigest()


def test_active_player_entries_are_compacted_in_place_without_payload_copy():
    entries = [
        {
            "sequence_id": 3,
            "event_type": "action",
            "payload": {"state_before": {"alive": True}, "state_after": {"alive": False}},
        },
        {
            "sequence_id": 1,
            "event_type": "action",
            "payload": {"state_before": {"alive": True}, "state_after": {"alive": True}},
        },
        {
            "sequence_id": 2,
            "event_type": "round_finished",
            "payload": {"state_before": {"alive": True}, "state_after": {"alive": True}},
        },
        {
            "sequence_id": 4,
            "event_type": "round_finished",
            "payload": {"state_before": {"alive": False}, "state_after": {"alive": False}},
        },
    ]
    original_identity = id(entries)
    original_payloads = [entry["payload"] for entry in entries]

    active, ignored = _active_entries_before_elimination(
        entries, compact_in_place=True
    )

    assert id(active) == original_identity
    assert ignored == 1
    assert [entry["sequence_id"] for entry in active] == [1, 2, 3]
    assert all(
        any(entry["payload"] is payload for entry in active)
        for payload in original_payloads[:3]
    )



def test_audit_resource_monitor_records_stage_volume_and_failure(tmp_path):
    from viewer.audit_runtime import AuditResourceMonitor

    source = tmp_path / "input.jsonl"
    source.write_bytes(b'{"value":1}\\n')
    monitor = AuditResourceMonitor()

    with monitor.measure("fixture_ingest", [source]) as stage:
        stage["records_processed"] = 1

    result = monitor.to_dict()
    assert result["complete"] is True
    assert result["stages"][0]["name"] == "fixture_ingest"
    assert result["stages"][0]["input_bytes"] == source.stat().st_size
    assert result["stages"][0]["records_processed"] == 1
    assert result["stages"][0]["duration_seconds"] >= 0

    failed = AuditResourceMonitor()
    with pytest.raises(RuntimeError):
        with failed.measure("failed_stage", [source]):
            raise RuntimeError("interrupted")
    assert failed.to_dict()["complete"] is False
    assert failed.to_dict()["stages"][0]["status"] == "failed"


def test_audit_checkpoint_rejects_changed_inputs_and_corrupt_outputs(tmp_path):
    from viewer.audit_runtime import AuditCheckpointStore

    source = tmp_path / "source.jsonl"
    source.write_text('{"decision":1}\\n', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    checkpoint = store.save_json("composition", [source], {"records": 1})
    assert checkpoint.is_file()
    assert store.load_json("composition", [source]) == {"records": 1}

    source.write_text('{"decision":2}\\n', encoding="utf-8")
    assert store.load_json("composition", [source]) is None

    store.save_json("composition", [source], {"records": 2})
    output = tmp_path / "checkpoints" / "composition.checkpoint.output.json"
    output.write_text('{"records":999}', encoding="utf-8")
    assert store.load_json("composition", [source]) is None




def test_partitioned_text_line_iterator_streams_without_materializing_parts(tmp_path, monkeypatch):
    from viewer.partitioned_artifacts import iter_partitioned_text_lines, write_partitioned_text

    source = tmp_path / "player_1_log.tft"
    records = [(index, f"[time] event {index}\n") for index in range(1, 1201)]
    write_partitioned_text(
        source,
        "TFT PLAYER LOG\n",
        records,
        max_bytes=1024,
        max_records=20,
    )

    def forbidden_read_bytes(self):
        raise AssertionError(f"text reader materialized {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    lines = list(iter_partitioned_text_lines(source, verify=True))
    assert len(lines) == 1201
    assert lines[0] == "TFT PLAYER LOG\n"
    assert lines[-1] == "[time] event 1200\n"


def test_raw_jsonl_line_iterator_streams_without_read_bytes(tmp_path, monkeypatch):
    from viewer.partitioned_artifacts import iter_partitioned_raw_jsonl_lines

    source = tmp_path / "composition_diagnostics.jsonl"
    source.write_bytes(b'{"diagnostics":{}}\n' * 1200)

    def forbidden_read_bytes(self):
        raise AssertionError(f"raw JSONL reader materialized {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    lines = list(iter_partitioned_raw_jsonl_lines(source, verify=True))
    assert len(lines) == 1200
    assert all(line.endswith(b"\n") for line in lines)


def test_composition_diagnostic_iterator_preserves_legacy_escaped_separators(tmp_path, monkeypatch):
    source = tmp_path / "composition_diagnostics.jsonl"
    source.write_bytes(
        b'{"diagnostics":{"label":"escaped\\\\nvalue"}}\\n'
        b'{"diagnostics":{"label":"second"}}'
    )

    def forbidden_read_bytes(self):
        raise AssertionError(f"diagnostic iterator materialized {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    errors = []
    records = list(iter_diagnostic_jsonl(source, errors))
    assert errors == []
    assert len(records) == 2
    assert records[0]["diagnostics"]["label"] == "escaped\\nvalue"


def test_strategic_pivot_iterator_streams_jsonl_records(tmp_path, monkeypatch):
    source = tmp_path / "strategic_direction_pivot.jsonl"
    source.write_bytes(
        b'{"phase":"SNAPSHOT","player_id":0}\n' * 900
    )

    def forbidden_read_bytes(self):
        raise AssertionError(f"pivot iterator materialized {self.name}")

    monkeypatch.setattr(Path, "read_bytes", forbidden_read_bytes)
    errors = []
    records = list(iter_direction_pivot_jsonl(source, errors))
    assert errors == []
    assert len(records) == 900
    assert records[-1]["phase"] == "SNAPSHOT"



def test_audit_resource_monitor_aborts_when_peak_rss_exceeds_budget(tmp_path, monkeypatch):
    import viewer.audit_runtime as audit_runtime

    source = tmp_path / "input.jsonl"
    source.write_text("fixture", encoding="utf-8")
    monkeypatch.setattr(audit_runtime, "_rss_bytes", lambda: 2048)
    monitor = audit_runtime.AuditResourceMonitor(max_memory_bytes=1024)
    stage = monitor.start("bounded_stage", [source])

    with pytest.raises(audit_runtime.AuditMemoryBudgetExceeded):
        monitor.finish(stage, records_processed=1)

    metrics = monitor.to_dict()
    assert metrics["complete"] is False
    assert metrics["memory_budget_bytes"] == 1024
    assert metrics["stages"][0]["status"] == "incomplete"
    assert metrics["stages"][0]["memory_budget_exceeded"] is True



def test_artifact_checkpoint_fingerprints_manifest_and_all_parts(tmp_path):
    from viewer.audit_runtime import AuditCheckpointStore, artifact_checkpoint_inputs

    base = tmp_path / "composition_diagnostics.jsonl"
    manifest = base.with_name(base.name + ".manifest.json")
    part = tmp_path / "composition_diagnostics.part-0001.jsonl"
    base.write_text('{"log_format":"tft_raw_jsonl_partitioned"}', encoding="utf-8")
    part.write_text('{"diagnostics":{}}\n', encoding="utf-8")
    manifest.write_text(
        json.dumps({"parts": [{"path": part.name}]}), encoding="utf-8"
    )
    inputs = artifact_checkpoint_inputs(base)
    assert set(inputs) == {base, manifest, part}

    store = AuditCheckpointStore(tmp_path / "checkpoints")
    store.save_json("composition", inputs, {"records": 1})
    assert store.load_json("composition", inputs) == {"records": 1}

    part.write_text('{"diagnostics":{"changed":true}}\n', encoding="utf-8")
    assert store.load_json("composition", artifact_checkpoint_inputs(base)) is None

    store.save_json("composition", artifact_checkpoint_inputs(base), {"records": 2})
    orphan = tmp_path / "composition_diagnostics.orphan.part-9999.jsonl"
    orphan.write_text('{"diagnostics":{"orphan":true}}\\n', encoding="utf-8")
    assert store.load_json("composition", artifact_checkpoint_inputs(base)) is None

def test_disk_backed_timelines_stream_to_json_in_decision_order(tmp_path):
    from viewer.audit_runtime import AuditCheckpointStore
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    timeline = DiskBackedJsonEntries()
    timeline.extend([
        {"player": "Jogador 2", "step": 1, "sequence_id": 3, "action": "SELL"},
        {"player": "Jogador 1", "step": 2, "sequence_id": 2, "action": "BUY"},
        {"player": "Jogador 1", "step": 1, "sequence_id": 1, "action": "ROLL"},
    ])
    timeline.sort_decisions()
    output = tmp_path / "audit.json"

    AuditCheckpointStore._atomic_write_json(
        output, {"decision_timeline": timeline, "complete": True}
    )

    document = json.loads(output.read_text(encoding="utf-8"))
    assert [item["action"] for item in document["decision_timeline"]] == [
        "ROLL", "BUY", "SELL"
    ]
    assert timeline[0]["action"] == "ROLL"
    assert len(timeline) == 3
    timeline.truncate(2)
    assert len(timeline) == 2
    assert timeline[0]["action"] == "SELL"
    timeline.close()



def test_partitioned_jsonl_writer_supports_viewer_worker_thread(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base)
    errors = []

    def append_from_worker():
        try:
            writer.append({
                "player_id": 0,
                "player_decision_sequence": 1,
                "decision_sequence": 1,
                "value": "written-from-worker",
            })
        except Exception as exc:
            errors.append(exc)

    worker = threading.Thread(target=append_from_worker)
    worker.start()
    worker.join()
    writer.close()

    assert errors == []
    records = read_partitioned_jsonl(tmp_path / "decision_context.manifest.json")
    assert len(records) == 1
    assert records[0]["value"] == "written-from-worker"


def test_sequence_validation_scopes_reused_player_counters_by_engine_episode(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=10)
    for episode_id, sequence in ((41, 1), (41, 2), (42, 1)):
        writer.append({
            "engine_instance_id": "engine-a",
            "engine_match_id": episode_id,
            "episode_id": episode_id,
            "player_id": 0,
            "player_decision_sequence": sequence,
        })
    writer.close()

    manifest = json.loads(
        (tmp_path / "decision_context.manifest.json").read_text(encoding="utf-8")
    )
    validation = manifest["sequence_validation"]
    assert validation == {
        "engine=engine-a|episode=41|player=0": {
            "sequence_count": 2, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
        "engine=engine-a|episode=42|player=0": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
    }


def test_global_decision_sequence_validation_collapses_per_player_snapshot_repeats(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=10)
    records = [
        (41, 0, 1, 100), (41, 1, 1, 100),
        (41, 0, 2, 101), (41, 1, 2, 101),
        (42, 0, 1, 1),
    ]
    for episode_id, player_id, player_sequence, global_sequence in records:
        writer.append({
            "engine_instance_id": "engine-a",
            "engine_match_id": episode_id,
            "episode_id": episode_id,
            "player_id": player_id,
            "player_decision_sequence": player_sequence,
            "decision_sequence": global_sequence,
        })
    writer.close()

    manifest = json.loads(
        (tmp_path / "decision_context.manifest.json").read_text(encoding="utf-8")
    )
    assert manifest["global_sequence_validation"] == {
        "engine=engine-a|episode=41": {
            "sequence_count": 2, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
        "engine=engine-a|episode=42": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
    }
    assert manifest["parts"][0]["first_sequence"] == 100
    assert manifest["parts"][0]["last_sequence"] == 1
    assert len(list(iter_partitioned_jsonl(
        tmp_path / "decision_context.manifest.json", verify=True
    ))) == len(records)


def test_global_decision_sequence_validation_detects_reappearance_out_of_order(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=10)
    for global_sequence in (100, 100, 101, 99):
        writer.append({
            "engine_match_id": 41,
            "player_id": 0,
            "player_decision_sequence": global_sequence,
            "decision_sequence": global_sequence,
        })
    writer.close()

    manifest = json.loads(
        (tmp_path / "decision_context.manifest.json").read_text(encoding="utf-8")
    )
    validation = manifest["global_sequence_validation"]["engine=unknown|episode=41"]
    assert validation["sequence_count"] == 3
    assert validation["duplicate_count"] == 0
    assert validation["out_of_order_count"] == 1


def test_legacy_partition_manifest_remains_readable_after_sequence_schema_upgrade(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=10)
    writer.append({
        "engine_match_id": 41,
        "player_id": 0,
        "player_decision_sequence": 1,
        "decision_sequence": 100,
    })
    writer.close()

    manifest_path = tmp_path / "decision_context.manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.pop("sequence_validation_version", None)
    manifest.pop("global_sequence_validation", None)
    # Simulate the legacy player-only scope emitted by schema v1.
    manifest["sequence_validation"] = {
        "0": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        }
    }
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    records = list(iter_partitioned_jsonl(manifest_path, verify=True))
    assert len(records) == 1
    assert records[0]["decision_sequence"] == 100


def test_replayable_context_stream_recomputes_v2_sequence_integrity_for_legacy_manifest(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(base, max_bytes=4096, max_records=10)
    for player_id in (0, 1):
        writer.append({
            "record_type": "policy_decision_context",
            "match_id": "session-a",
            "engine_instance_id": "engine-a",
            "engine_match_id": 41,
            "episode_id": 41,
            "player_id": player_id,
            "player_decision_sequence": 1,
            "decision_sequence": 100,
        })
    writer.close()

    manifest_path = tmp_path / "decision_context.manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.pop("sequence_validation_version", None)
    manifest.pop("global_sequence_validation", None)
    manifest["sequence_validation"] = {
        "0": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
        "1": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
    }
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    stream = load_action_evaluator_context_records(tmp_path)
    assert len(list(stream)) == 2
    assert stream.sequence_validation == {
        "engine=engine-a|episode=41|player=0": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
        "engine=engine-a|episode=41|player=1": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        },
    }
    assert stream.global_sequence_validation == {
        "engine=engine-a|episode=41": {
            "sequence_count": 1, "duplicate_count": 0,
            "out_of_order_count": 0, "gap_count": 0,
        }
    }



def test_player_log_writer_keeps_legacy_limits_but_never_partitions_or_writes_json(tmp_path, monkeypatch):
    from viewer.player_logs import PlayerJsonLogWriter

    catalog = tmp_path / "units.json"
    catalog.write_text("[]", encoding="utf-8")
    monkeypatch.delenv("TFT_VIEWER_TFT_MAX_BYTES", raising=False)
    monkeypatch.delenv("TFT_VIEWER_TFT_MAX_RECORDS", raising=False)
    monkeypatch.delenv("TFT_VIEWER_JSON_MAX_BYTES", raising=False)
    monkeypatch.delenv("TFT_VIEWER_JSON_MAX_RECORDS", raising=False)
    writer = PlayerJsonLogWriter(
        tmp_path / "default-single-file",
        match_id="single-file-default",
        checkpoint_sha256="abc",
        seed=1,
        deterministic=True,
        catalog_path=catalog,
    )
    assert writer.max_tft_bytes > 2 * 1024 * 1024 * 1024
    assert writer.max_tft_records > 2_000_000
    assert writer.max_json_bytes > 2 * 1024 * 1024 * 1024
    assert writer.max_json_records > 2_000_000
    writer.close()
    default_dir = tmp_path / "default-single-file"
    assert len(list(default_dir.glob("player_*_log.tft"))) == 8
    assert not list(default_dir.glob("*.json"))
    assert not list(default_dir.glob("*.part-*"))

    monkeypatch.setenv("TFT_VIEWER_TFT_MAX_BYTES", "4096")
    monkeypatch.setenv("TFT_VIEWER_TFT_MAX_RECORDS", "12")
    monkeypatch.setenv("TFT_VIEWER_JSON_MAX_BYTES", "8192")
    monkeypatch.setenv("TFT_VIEWER_JSON_MAX_RECORDS", "24")
    overridden = PlayerJsonLogWriter(
        tmp_path / "explicit-partition",
        match_id="explicit-partition",
        checkpoint_sha256="abc",
        seed=1,
        deterministic=True,
        catalog_path=catalog,
    )
    assert overridden.max_tft_bytes == 4096
    assert overridden.max_tft_records == 12
    assert overridden.max_json_bytes == 8192
    assert overridden.max_json_records == 24
    overridden.close()
    override_dir = tmp_path / "explicit-partition"
    assert len(list(override_dir.glob("player_*_log.tft"))) == 8
    assert not list(override_dir.glob("*.json"))
    assert not list(override_dir.glob("*.part-*"))
