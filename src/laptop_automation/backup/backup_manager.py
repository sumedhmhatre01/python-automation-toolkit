"""Create timestamped ZIP backups of selected directories."""

import os
import stat
from datetime import datetime
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from laptop_automation.core.exceptions import (
    FileOperationError,
    ValidationError,
)


def validate_backup_paths(
    source: Path,
    destination: Path,
) -> None:
    """Validate backup source and destination directories."""
    if not source.is_dir():
        raise FileOperationError(
            f"Invalid source directory: {source}"
        )

    if destination.exists() and not destination.is_dir():
        raise ValidationError(
            "Backup destination must be a directory."
        )

    source = source.resolve()
    destination = destination.resolve()

    if source == destination:
        raise ValidationError(
            "Source and destination cannot be the same."
        )

    if destination.is_relative_to(source):
        raise ValidationError(
            "Backup destination cannot be inside "
            "the source directory."
        )


def generate_backup_name(source: Path) -> str:
    """Generate a timestamp-based ZIP filename."""
    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    folder_name = source.name or "backup"

    return f"{folder_name}_{timestamp}.zip"


def is_link(path: Path) -> bool:
    """Identify symbolic links and Windows reparse points."""
    info = path.lstat()

    if stat.S_ISLNK(info.st_mode):
        return True

    attributes = getattr(
        info,
        "st_file_attributes",
        0,
    )

    return bool(
        attributes
        & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    )


def raise_walk_error(error: OSError) -> None:
    """Stop backup when a directory cannot be scanned."""
    raise error


def create_backup(
    source: Path,
    destination: Path,
) -> Path:
    """Create a ZIP backup without overwriting existing backups."""
    backup_path = None
    created = False

    try:
        validate_backup_paths(source, destination)

        source = source.resolve()
        destination = destination.resolve()

        destination.mkdir(
            parents=True,
            exist_ok=True,
        )

        backup_name = generate_backup_name(source)
        backup_path = destination / backup_name

        with backup_path.open("xb") as output:
            created = True

            with ZipFile(
                output,
                mode="w",
                compression=ZIP_DEFLATED,
                allowZip64=True,
                strict_timestamps=False,
            ) as archive:

                for root, directories, files in os.walk(
                    source,
                    topdown=True,
                    onerror=raise_walk_error,
                    followlinks=False,
                ):
                    current_directory = Path(root)

                    directories[:] = sorted(
                        name
                        for name in directories
                        if not is_link(
                            current_directory / name
                        )
                    )

                    if current_directory != source:
                        relative_directory = (
                            current_directory.relative_to(source)
                        )

                        archive.writestr(
                            relative_directory.as_posix() + "/",
                            b"",
                        )

                    for filename in sorted(files):
                        file_path = current_directory / filename

                        if is_link(file_path):
                            continue

                        if not stat.S_ISREG(
                            file_path.stat().st_mode
                        ):
                            continue

                        archive.write(
                            file_path,
                            arcname=file_path.relative_to(source),
                        )

        return backup_path

    except FileExistsError as exc:
        if not created:
            raise FileOperationError(
                f"Backup or destination already exists: "
                f"{exc.filename}"
            ) from exc

        if backup_path is not None:
            backup_path.unlink(missing_ok=True)

        raise FileOperationError(
            f"Backup failed: {exc}"
        ) from exc

    except (OSError, RuntimeError, ValueError) as exc:
        if created and backup_path is not None:
            try:
                backup_path.unlink(missing_ok=True)
            except OSError:
                pass

        raise FileOperationError(
            f"Could not create backup: {exc}"
        ) from exc