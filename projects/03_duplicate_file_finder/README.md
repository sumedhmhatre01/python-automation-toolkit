# Project 03 — Duplicate File Finder

A Python-based utility that identifies duplicate files using
SHA-256 hashing and estimates redundant storage consumption.

## Features

- SHA-256 content-based duplicate detection
- Recursive directory scanning
- File size comparison before hashing
- Memory-efficient chunk-based file reading
- Duplicate file grouping
- Redundant storage estimation
- Command-line interface
- Exception handling
- Automated unit tests

## Technology Stack

- Python
- hashlib
- pathlib
- collections
- pytest

## Architecture

```text
Directory Input
       |
       v
Recursive File Scanning
       |
       v
Group Files by Size
       |
       v
Calculate SHA-256 Hashes
       |
       v
Identify Duplicate Groups
       |
       v
Generate Duplicate Report
```

## Project Structure

```text
src/laptop_automation/filesystem/
└── duplicate_finder.py

tests/unit/
└── test_duplicate_finder.py

projects/03_duplicate_file_finder/
└── README.md
```

## Usage

Run from the repository root:

```bash
python automation.py find-duplicates --source test_duplicates
```

For a custom directory:

```bash
python automation.py find-duplicates --source "C:/Documents"
```

## Example Output

```text
DUPLICATE FILE REPORT
==================================================

Group 1:
  report.txt
  report_copy.txt

Group 2:
  image.jpg
  image_backup.jpg

==================================================
Duplicate groups: 2
Redundant files: 2
Redundant data: 5,242,880 bytes
Estimated savings: 5.00 MiB
No files were modified.
```

## Testing

Run the complete test suite:

```bash
python -m pytest
```

Run only duplicate finder tests:

```bash
python -m pytest tests/unit/test_duplicate_finder.py -v
```

## Safety

The duplicate finder operates in read-only mode.

- No automatic file deletion
- No file modification
- No file renaming
- No file movement

Storage savings are estimates and may differ from actual
recoverable disk space, particularly for hard-linked files.

## Dependencies

The duplicate finder uses Python standard libraries.
No additional runtime packages are required for this module.