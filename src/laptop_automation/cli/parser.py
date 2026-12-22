import argparse


def create_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="laptop-automation",
        description="Python Laptop Automation Toolkit",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        title="commands",
    )

    # Toolkit Version
    subparsers.add_parser(
        "version",
        help="Show toolkit version.",
    )

    # Project 01 - Automatic File Organizer
    organize_parser = subparsers.add_parser(
        "organize-downloads",
        help="Organize files in a selected folder.",
    )

    organize_parser.add_argument(
        "--source",
        type=str,
        help="Folder to organize. Defaults to the Downloads folder.",
    )

    organize_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files.",
    )

    # Project 02 - Batch File Renamer
    rename_parser = subparsers.add_parser(
        "rename-files",
        help="Batch rename files in a selected folder.",
    )

    rename_parser.add_argument(
        "--source",
        type=str,
        required=True,
        help="Folder containing the files to rename.",
    )

    rename_parser.add_argument(
        "--prefix",
        type=str,
        required=True,
        help="Prefix to use for the new filenames.",
    )

    rename_parser.add_argument(
        "--padding",
        type=int,
        default=3,
        help="Number of digits for numbering. Defaults to 3.",
    )

    rename_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without renaming files.",
    )

    # Project 03 - Duplicate File Finder
    duplicate_parser = subparsers.add_parser(
        "find-duplicates",
        help="Find duplicate files using SHA-256.",
    )

    duplicate_parser.add_argument(
        "--source",
        type=str,
        required=True,
        help="Directory to scan for duplicate files.",
    )

    # Project 04 - System Resource Monitor
    subparsers.add_parser(
        "system-info",
        help="Display system information and resource usage.",
    )

    # Project 05 - Excel and CSV Automation
    process_parser = subparsers.add_parser(
        "process-data",
        help="Process, merge and convert Excel and CSV files.",
    )

    process_parser.add_argument(
        "--source",
        type=str,
        nargs="+",
        required=True,
        help="One or more input CSV or XLSX files.",
    )

    process_parser.add_argument(
        "--output",
        type=str,
        required=True,
        help="Output CSV or XLSX file path.",
    )

    process_parser.add_argument(
        "--remove-duplicates",
        action="store_true",
        help="Remove duplicate rows before exporting.",
    )

    # Project 06 - Automatic File Backup
    backup_parser = subparsers.add_parser(
        "backup",
        help="Create a timestamped ZIP backup of a folder.",
    )

    backup_parser.add_argument(
        "--source",
        type=str,
        required=True,
        help="Source directory to back up.",
    )

    backup_parser.add_argument(
        "--destination",
        type=str,
        required=True,
        help="Destination directory for the ZIP backup.",
    )

    return parser