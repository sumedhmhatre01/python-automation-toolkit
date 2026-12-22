from pathlib import Path

from laptop_automation.backup.backup_manager import (
    create_backup,
)
from laptop_automation.cli.parser import create_parser
from laptop_automation.core.exceptions import (
    FileOperationError,
    ValidationError,
)
from laptop_automation.core.logger import setup_logger
from laptop_automation.filesystem.batch_renamer.renamer import (
    execute_renames,
    plan_renames,
)
from laptop_automation.filesystem.duplicate_finder import (
    calculate_wasted_space,
    find_duplicates,
)
from laptop_automation.filesystem.organizer import (
    execute_organization,
    plan_organization,
)

VERSION = "0.1.0"


def get_downloads_directory() -> Path:
    """Return the user's default Downloads directory."""
    return Path.home() / "Downloads"


# Project 01 - Automatic File Organizer


def display_organization_plan(
    operations,
    downloads_directory: Path,
) -> None:
    """Display the planned file organization operations."""
    for operation in operations:
        destination = operation.destination.relative_to(
            downloads_directory
        )

        print(f"{operation.source.name} -> {destination}")


def handle_organize_downloads(
    source: str | None = None,
    dry_run: bool = False,
) -> None:
    """Preview or execute file organization."""
    logger = setup_logger()

    if source is None:
        directory = get_downloads_directory()
    else:
        directory = Path(source).expanduser()

    logger.info(
        "Checking organization directory: %s",
        directory,
    )

    try:
        operations = plan_organization(directory)

    except FileOperationError as exc:
        print(f"Error: {exc}")

        logger.error(
            "Could not access organization directory: %s",
            exc,
        )
        return

    if not operations:
        print("No supported files found.")
        return

    print()
    print("DRY RUN" if dry_run else "ORGANIZATION PLAN")
    print("=" * 50)

    if dry_run:
        print("No files will be moved.")

    print()

    display_organization_plan(
        operations,
        directory,
    )

    if dry_run:
        return

    print(f"\n{len(operations)} file(s) will be moved.\n")

    confirmation = input(
        "Do you want to continue? [y/N]: "
    ).strip().lower()

    if confirmation not in {"y", "yes"}:
        print("Operation cancelled.")
        logger.info("File organization cancelled by user.")
        return

    print("\nOrganizing files...")

    try:
        moved_files = execute_organization(operations)

    except Exception:
        logger.exception("File organization failed.")
        print("An error occurred while organizing the files.")
        return

    print(f"\nSuccessfully moved {len(moved_files)} file(s).")

    logger.info(
        "Successfully moved %d file(s).",
        len(moved_files),
    )


# Project 02 - Batch File Renamer


def display_rename_plan(operations) -> None:
    """Display the planned file rename operations."""
    for operation in operations:
        print(
            f"{operation.source.name} -> "
            f"{operation.destination.name}"
        )


def handle_rename_files(
    source: str,
    prefix: str,
    padding: int = 3,
    dry_run: bool = False,
) -> None:
    """Preview or execute batch renaming."""
    logger = setup_logger()
    directory = Path(source).expanduser()

    logger.info(
        "Checking rename directory: %s",
        directory,
    )

    try:
        operations = plan_renames(
            directory=directory,
            prefix=prefix,
            padding=padding,
        )

    except (FileOperationError, ValidationError) as exc:
        print(f"Error: {exc}")

        logger.error(
            "Could not create rename plan: %s",
            exc,
        )
        return

    if not operations:
        print("No files found.")
        return

    print()
    print("DRY RUN" if dry_run else "RENAME PLAN")
    print("=" * 50)

    if dry_run:
        print("No files will be renamed.")

    print()

    display_rename_plan(operations)

    if dry_run:
        return

    print(f"\n{len(operations)} file(s) will be renamed.\n")

    confirmation = input(
        "Do you want to continue? [y/N]: "
    ).strip().lower()

    if confirmation not in {"y", "yes"}:
        print("Operation cancelled.")
        logger.info("Batch rename cancelled by user.")
        return

    print("\nRenaming files...")

    try:
        renamed_files = execute_renames(operations)

    except FileOperationError as exc:
        logger.error(
            "Batch rename failed: %s",
            exc,
        )

        print(f"Error: {exc}")
        return

    print(
        f"\nSuccessfully renamed "
        f"{len(renamed_files)} file(s)."
    )

    logger.info(
        "Successfully renamed %d file(s).",
        len(renamed_files),
    )


# Project 03 - Duplicate File Finder


def handle_find_duplicates(source: str) -> None:
    """Report duplicate files without modifying them."""
    directory = Path(source).expanduser()

    print("Scanning directory...")
    print(f"Directory: {directory}")

    try:
        duplicates = find_duplicates(directory)

        wasted_space = calculate_wasted_space(
            duplicates
        )

    except FileOperationError as exc:
        print(f"Error: {exc}")
        return

    if not duplicates:
        print("No duplicate files found.")
        return

    print("\nDUPLICATE FILE REPORT")
    print("=" * 50)

    for index, group in enumerate(duplicates, start=1):
        print(f"\nGroup {index}:")

        for file in group:
            print(f"  {file.relative_to(directory)}")

    redundant_files = sum(
        len(group) - 1 for group in duplicates
    )

    print()
    print("=" * 50)
    print(f"Duplicate groups: {len(duplicates)}")
    print(f"Redundant files: {redundant_files}")
    print(f"Redundant data: {wasted_space:,} bytes")

    print(
        f"Estimated savings: "
        f"{wasted_space / (1024 * 1024):.2f} MiB"
    )

    print("No files were modified.")


# Project 04 - System Resource Monitor


def handle_system_info() -> None:
    """Display system information and resource usage."""
    try:
        import psutil

    except ModuleNotFoundError as exc:
        if exc.name != "psutil":
            raise

        print(
            "Missing psutil. Run: "
            "python -m pip install -r requirements.txt"
        )
        return

    from laptop_automation.system.system_monitor import (
        get_system_report,
    )

    print("Collecting system information...")

    try:
        report = get_system_report()

    except (OSError, psutil.Error) as exc:
        print(f"Error collecting system information: {exc}")
        return

    system = report["system"]
    memory = report["memory"]
    disk = report["disk"]

    print()
    print("SYSTEM RESOURCE REPORT")
    print("=" * 50)

    print("\nSYSTEM INFORMATION")
    print("-" * 50)

    print(
        f"Operating System : "
        f"{system['os']} {system['release']}"
    )

    print(f"Architecture     : {system['architecture']}")
    print(f"Processor        : {system['processor']}")

    print(
        f"Physical Cores   : "
        f"{system['physical_cores'] or 'Unknown'}"
    )

    print(
        f"Logical Cores    : "
        f"{system['logical_cores'] or 'Unknown'}"
    )

    print(f"System Uptime    : {report['uptime']}")

    print("\nCPU USAGE")
    print("-" * 50)
    print(f"CPU Usage        : {report['cpu_usage']}%")

    print("\nMEMORY USAGE")
    print("-" * 50)
    print(f"Total RAM        : {memory['total']} GiB")
    print(f"Used RAM         : {memory['used']} GiB")
    print(f"Available RAM    : {memory['available']} GiB")
    print(f"Memory Usage     : {memory['percent']}%")

    print("\nDISK USAGE")
    print("-" * 50)
    print(f"Drive            : {disk['drive']}")
    print(f"Total Storage    : {disk['total']} GiB")
    print(f"Used Storage     : {disk['used']} GiB")
    print(f"Free Storage     : {disk['free']} GiB")
    print(f"Disk Usage       : {disk['percent']}%")

    print()
    print("=" * 50)
    print("System report generated successfully.")


# Project 05 - Excel and CSV Automation


def handle_process_data(
    source: list[str],
    output: str,
    remove_duplicates: bool = False,
) -> None:
    """Process, merge and convert Excel and CSV files."""
    try:
        from laptop_automation.documents.data_processor import (
            process_data,
        )

    except ModuleNotFoundError as exc:
        if exc.name not in {"pandas", "openpyxl"}:
            raise

        print(
            "Missing dependency. Run: "
            "python -m pip install -r requirements.txt"
        )
        return

    input_files = [
        Path(file).expanduser()
        for file in source
    ]

    output_path = Path(output).expanduser()

    print()
    print("EXCEL AND CSV AUTOMATION")
    print("=" * 50)

    print("\nINPUT FILES")
    print("-" * 50)

    for file in input_files:
        print(f"  {file}")

    print()
    print(f"Output file       : {output_path}")
    print(f"Total input files : {len(input_files)}")

    print(
        "Remove duplicates : "
        f"{'Yes' if remove_duplicates else 'No'}"
    )

    print("\nProcessing data...")

    try:
        row_count = process_data(
            input_files=input_files,
            output_path=output_path,
            drop_duplicates=remove_duplicates,
        )

    except (FileOperationError, ValidationError) as exc:
        print(f"Error: {exc}")
        return

    except ImportError as exc:
        print(f"Dependency error: {exc}")
        print(
            "Run: python -m pip install -r requirements.txt"
        )
        return

    print()
    print("PROCESSING REPORT")
    print("=" * 50)
    print(f"Files processed   : {len(input_files)}")
    print(f"Rows exported     : {row_count}")

    print(
        f"Output format     : "
        f"{output_path.suffix[1:].upper()}"
    )

    print(f"Output location   : {output_path.resolve()}")

    print()
    print("Data processed successfully.")
    print("Original input files remain unchanged.")


# Project 06 - Automatic File Backup


def handle_backup(
    source: str,
    destination: str,
) -> None:
    """Create a timestamped ZIP backup."""
    source_path = Path(source).expanduser()
    destination_path = Path(destination).expanduser()

    print()
    print("AUTOMATIC FILE BACKUP")
    print("=" * 50)

    print(f"Source directory      : {source_path}")
    print(f"Destination directory : {destination_path}")

    print("\nCreating ZIP backup...")

    try:
        backup_path = create_backup(
            source=source_path,
            destination=destination_path,
        )

    except (
        FileOperationError,
        ValidationError,
        OSError,
    ) as exc:
        print(f"Error: {exc}")
        return

    try:
        backup_size = backup_path.stat().st_size

    except OSError as exc:
        print(f"Backup created: {backup_path}")
        print(f"Could not retrieve backup size: {exc}")
        return

    print()
    print("BACKUP REPORT")
    print("=" * 50)

    print(f"Backup name     : {backup_path.name}")
    print(f"Backup location : {backup_path.resolve()}")
    print(f"Backup format   : ZIP")
    print(f"Backup size     : {backup_size:,} bytes")

    print(
        f"Backup size     : "
        f"{backup_size / (1024 * 1024):.2f} MiB"
    )

    print()
    print("Backup created successfully.")
    print("Original files remain unchanged.")


# Main Command-Line Interface


def main() -> None:
    """Run the command-line interface."""
    parser = create_parser()
    args = parser.parse_args()

    if args.command == "version":
        print(f"Laptop Automation Toolkit v{VERSION}")

    elif args.command == "organize-downloads":
        handle_organize_downloads(
            source=args.source,
            dry_run=args.dry_run,
        )

    elif args.command == "rename-files":
        handle_rename_files(
            source=args.source,
            prefix=args.prefix,
            padding=args.padding,
            dry_run=args.dry_run,
        )

    elif args.command == "find-duplicates":
        handle_find_duplicates(
            source=args.source,
        )

    elif args.command == "system-info":
        handle_system_info()

    elif args.command == "process-data":
        handle_process_data(
            source=args.source,
            output=args.output,
            remove_duplicates=args.remove_duplicates,
        )

    elif args.command == "backup":
        handle_backup(
            source=args.source,
            destination=args.destination,
        )

    else:
        parser.print_help()


if __name__ == "__main__":
    main()