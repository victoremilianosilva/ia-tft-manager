from viewer.audit_path_redaction import redact_local_paths, redact_path_fields


def test_redacts_windows_user_home_and_temp_paths_preserving_command_details():
    text = r"python C:\Users\alice\Desktop\repo\scripts\audit.py --out-dir C:\Users\alice\AppData\Local\Temp\audit-123 --strict"
    redacted = redact_local_paths(text)

    assert "C:\\Users\\alice" not in redacted
    assert "AppData\\Local\\Temp" not in redacted
    assert "<LOCAL_PATH>" in redacted
    assert "python" in redacted
    assert "scripts\\audit.py" not in redacted or "audit.py" in redacted
    assert "--strict" in redacted


def test_redacts_posix_home_and_temp_paths():
    text = "python /home/alice/project/scripts/audit.py --out-dir /tmp/audit-abc --strict"
    redacted = redact_local_paths(text)

    assert "/home/alice" not in redacted
    assert "/tmp/audit-abc" not in redacted
    assert "audit.py" in redacted
    assert "--strict" in redacted


def test_recursively_redacts_report_strings_without_mutating_source():
    source = {
        "command": [r"C:\Users\alice\venv\Scripts\python.exe", "--strict"],
        "diagnostic": "working_directory=/home/alice/project",
        "duration": 12.5,
    }
    result = redact_path_fields(source)

    assert "<LOCAL_PATH>" in result["command"][0]
    assert "<LOCAL_PATH>" in result["diagnostic"]
    assert result["duration"] == 12.5
    assert "alice" in source["command"][0]



def test_training_provenance_markdown_redacts_checkpoint_path():
    from viewer.audit_training_provenance import format_training_provenance

    report = format_training_provenance({
        "status": "not_linked",
        "checkpoint_path": r"C:\\Users\\alice\\Desktop\\repo\\checkpoint.pt",
        "errors": [],
        "warnings": [],
        "source_identity": {"status": "not_recorded"},
    })

    assert "alice" not in report
    assert "checkpoint.pt" in report
    assert "<LOCAL_PATH>" in report


def test_performance_markdown_redacts_path_in_telemetry_error():
    from viewer.audit_runtime import format_audit_resource_metrics_markdown

    report = format_audit_resource_metrics_markdown({
        "stages": [],
        "complete": True,
        "telemetry_persistence": {
            "write_failures": 1,
            "recovered": False,
            "last_error": r"PermissionError: C:\\Users\\alice\\AppData\\Local\\Temp\\metrics.json",
        },
    })

    assert "alice" not in report
    assert "metrics.json" in report
    assert "<LOCAL_PATH>" in report
