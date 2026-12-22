from pathlib import Path
from zipfile import ZipFile

import pytest

from laptop_automation.backup.backup_manager import (
    create_backup,
    generate_backup_name,
    validate_backup_paths,
)
from laptop_automation.core.exceptions import (
    FileOperationError,
    ValidationError,
)


def test_generate_backup_name():
    source = Path("documents")

    name = generate_backup_name(source)

    assert name.startswith("documents_")
    assert name.endswith(".zip")


def test_valid_backup_paths(tmp_path):
    source = tmp_path / "source"
    destination = tmp_path / "backups"

    source.mkdir()

    validate_backup_paths(source, destination)


def test_missing_source_directory(tmp_path):
    source = tmp_path / "missing"
    destination = tmp_path / "backups"

    with pytest.raises(FileOperationError):
        create_backup(source, destination)


def test_same_source_and_destination(tmp_path):
    source = tmp_path / "documents"
    source.mkdir()

    with pytest.raises(ValidationError):
        create_backup(source, source)


def test_destination_inside_source(tmp_path):
    source = tmp_path / "documents"
    destination = source / "backups"

    source.mkdir()

    with pytest.raises(ValidationError):
        create_backup(source, destination)


def test_invalid_destination_file(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backup.txt"

    source.mkdir()
    destination.write_text(
        "Existing file",
        encoding="utf-8",
    )

    with pytest.raises(ValidationError):
        create_backup(source, destination)


def test_create_backup(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    source.mkdir()

    (source / "file.txt").write_text(
        "Hello Python",
        encoding="utf-8",
    )

    backup = create_backup(source, destination)

    assert backup.exists()
    assert backup.suffix == ".zip"

    with ZipFile(backup, "r") as archive:
        assert "file.txt" in archive.namelist()
        assert archive.read("file.txt") == b"Hello Python"
        assert archive.testzip() is None


def test_nested_folder_backup(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    nested = source / "reports"
    nested.mkdir(parents=True)

    (nested / "report.txt").write_text(
        "Monthly Report",
        encoding="utf-8",
    )

    backup = create_backup(source, destination)

    with ZipFile(backup, "r") as archive:
        assert "reports/report.txt" in archive.namelist()


def test_empty_folder_backup(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    source.mkdir()

    backup = create_backup(source, destination)

    assert backup.exists()

    with ZipFile(backup, "r") as archive:
        assert archive.namelist() == []


def test_empty_subfolder_preserved(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    (source / "empty").mkdir(parents=True)

    backup = create_backup(source, destination)

    with ZipFile(backup, "r") as archive:
        assert "empty/" in archive.namelist()


def test_original_files_preserved(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    source.mkdir()

    original = source / "original.txt"

    original.write_text(
        "Important Data",
        encoding="utf-8",
    )

    create_backup(source, destination)

    assert original.exists()

    assert original.read_text(
        encoding="utf-8"
    ) == "Important Data"


def test_existing_backup_not_overwritten(
    tmp_path,
    monkeypatch,
):
    source = tmp_path / "documents"
    destination = tmp_path / "backups"

    source.mkdir()
    destination.mkdir()

    existing = destination / "existing.zip"
    existing.write_bytes(b"Original backup")

    monkeypatch.setattr(
        "laptop_automation.backup.backup_manager."
        "generate_backup_name",
        lambda source: "existing.zip",
    )

    with pytest.raises(FileOperationError):
        create_backup(source, destination)

    assert existing.read_bytes() == b"Original backup"


def test_destination_created_automatically(tmp_path):
    source = tmp_path / "documents"
    destination = tmp_path / "new" / "backups"

    source.mkdir()

    create_backup(source, destination)

    assert destination.is_dir()