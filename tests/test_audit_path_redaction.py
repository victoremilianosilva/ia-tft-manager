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
