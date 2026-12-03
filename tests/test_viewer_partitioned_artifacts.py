import json

import pytest

from viewer.partitioned_artifacts import (
    PartitionedJsonlWriter,
    read_partitioned_jsonl,
    read_partitioned_text,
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
        read_partitioned_text(base)


def test_partitioned_jsonl_rotates_and_round_trips_without_loss(tmp_path):
    base = tmp_path / "decision_context.jsonl"
    writer = PartitionedJsonlWriter(
        base, max_bytes=1024, max_records=2,
        metadata={"match_id": "match-1"},
    )
    expected = [
        {"decision_sequence": index, "player_id": index % 8, "unicode": "ação-" + "x" * 400}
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
