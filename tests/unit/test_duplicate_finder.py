from pathlib import Path

import pytest

from laptop_automation.core.exceptions import FileOperationError
from laptop_automation.filesystem.duplicate_finder import (
    calculate_file_hash,
    calculate_wasted_space,
    find_duplicates,
)


def test_identical_file_hashes(tmp_path: Path):
    first = tmp_path / "first.txt"
    second = tmp_path / "second.txt"

    first.write_text("Python", encoding="utf-8")
    second.write_text("Python", encoding="utf-8")

    assert calculate_file_hash(first) == calculate_file_hash(second)


def test_find_duplicates(tmp_path: Path):
    first = tmp_path / "first.txt"
    second = tmp_path / "second.txt"
    third = tmp_path / "third.txt"

    first.write_text("Hello", encoding="utf-8")
    second.write_text("Hello", encoding="utf-8")
    third.write_text("World", encoding="utf-8")

    duplicates = find_duplicates(tmp_path)

    assert len(duplicates) == 1
    assert set(duplicates[0]) == {first, second}


def test_no_duplicates(tmp_path: Path):
    (tmp_path / "a.txt").write_text("Apple", encoding="utf-8")
    (tmp_path / "b.txt").write_text("Mango", encoding="utf-8")

    assert find_duplicates(tmp_path) == []


def test_empty_directory(tmp_path: Path):
    assert find_duplicates(tmp_path) == []


def test_missing_directory(tmp_path: Path):
    with pytest.raises(FileOperationError):
        find_duplicates(tmp_path / "missing")


def test_nested_duplicates(tmp_path: Path):
    folder = tmp_path / "subfolder"
    folder.mkdir()

    first = tmp_path / "original.txt"
    second = folder / "copy.txt"

    first.write_text("Python", encoding="utf-8")
    second.write_text("Python", encoding="utf-8")

    duplicates = find_duplicates(tmp_path)

    assert len(duplicates) == 1
    assert set(duplicates[0]) == {first, second}


def test_calculate_wasted_space(tmp_path: Path):
    first = tmp_path / "a.txt"
    second = tmp_path / "b.txt"
    third = tmp_path / "c.txt"

    for file in (first, second, third):
        file.write_bytes(b"Hello")

    duplicates = find_duplicates(tmp_path)

    assert calculate_wasted_space(duplicates) == 10


def test_missing_file_hash(tmp_path: Path):
    with pytest.raises(FileOperationError):
        calculate_file_hash(tmp_path / "missing.txt")
