"""Find duplicate files using SHA-256 hashing."""

import hashlib
from collections import defaultdict
from pathlib import Path

from laptop_automation.core.exceptions import FileOperationError

CHUNK_SIZE = 1024 * 1024


def calculate_file_hash(file_path: Path) -> str:
    """Calculate the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with file_path.open("rb") as file:
            while chunk := file.read(CHUNK_SIZE):
                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as exc:
        raise FileOperationError(f"Could not read file: {file_path}") from exc


def find_duplicates(directory: Path) -> list[list[Path]]:
    """Find groups of files with identical content."""
    if not directory.is_dir():
        raise FileOperationError(f"Invalid directory: {directory}")

    size_groups = defaultdict(list)
    duplicates = []

    try:
        for path in sorted(directory.rglob("*")):
            if not path.is_symlink() and path.is_file():
                size_groups[path.stat().st_size].append(path)

    except OSError as exc:
        raise FileOperationError(f"Could not scan directory: {directory}") from exc

    for files in size_groups.values():
        if len(files) < 2:
            continue

        hash_groups = defaultdict(list)

        for file_path in files:
            file_hash = calculate_file_hash(file_path)
            hash_groups[file_hash].append(file_path)

        for group in hash_groups.values():
            if len(group) > 1:
                duplicates.append(group)

    return duplicates


def calculate_wasted_space(
    duplicates: list[list[Path]],
) -> int:
    """Estimate redundant file content size in bytes."""
    try:
        return sum(
            group[0].stat().st_size * (len(group) - 1)
            for group in duplicates
            if len(group) > 1
        )

    except OSError as exc:
        raise FileOperationError("Could not calculate redundant file size.") from exc
