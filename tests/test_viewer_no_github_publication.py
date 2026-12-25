from pathlib import Path


def test_viewer_has_no_github_audit_publisher_or_upload_controls():
    root = Path(__file__).resolve().parents[1]
    assert not (root / "viewer" / "audit_publication.py").exists()

    main_source = (root / "viewer" / "main.py").read_text(encoding="utf-8")
    audit_source = (root / "viewer" / "audit_window.py").read_text(encoding="utf-8")
    session_source = (root / "viewer" / "session.py").read_text(encoding="utf-8")

    for source in (main_source, audit_source, session_source):
        assert "publish_viewer_session" not in source
        assert "viewer.audit_publication" not in source

    assert "Gerar auditoria completa e publicar" not in main_source
    assert "Publicar auditoria existente" not in audit_source
    assert "Gerar MDs + exportar PPO" in audit_source
    assert "export_existing_context" in audit_source
    assert "_publish_existing_audit" not in main_source + audit_source
    assert "self.session.close()" in main_source


def test_training_entrypoints_do_not_import_audit_publication():
    root = Path(__file__).resolve().parents[1]
    paths = (
        root / "scripts" / "train_main.py",
        root / "viewer" / "trainer.py",
        root / "viewer" / "rollout.py",
    )
    for path in paths:
        if path.exists():
            source = path.read_text(encoding="utf-8")
            assert "viewer.audit_publication" not in source
