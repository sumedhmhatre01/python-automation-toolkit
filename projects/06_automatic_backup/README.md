# Project 06 — Automatic File Backup

A Python-based backup utility that creates timestamped ZIP
archives of selected directories while preserving original
files and folder structures.

## Features

- Automatic timestamp-based backup naming
- ZIP compression
- Recursive file and folder backup
- Empty directory preservation
- Source and destination validation
- Automatic destination directory creation
- Existing backup overwrite protection
- ZIP64 support for large archives
- Command-line integration
- Automated unit testing

## Technology Stack

- Python
- pathlib
- zipfile
- datetime
- os
- stat
- pytest

## Architecture

```text
Source Directory
        |
        v
Validate Source and Destination
        |
        v
Generate Timestamped Filename
        |
        v
Scan Files and Subdirectories
        |
        v
Create Compressed ZIP Archive
        |
        v
Generate Backup Report
```

## Project Structure

```text
src/laptop_automation/backup/
├── __init__.py
└── backup_manager.py

tests/unit/
└── test_backup_manager.py

projects/06_automatic_backup/
└── README.md
```

## Installation

The backup module uses Python standard libraries.

No additional runtime dependencies are required for this module.

## Usage

Run the following command from the repository root:

```bash
python automation.py backup --source documents --destination backups
```

### Custom Directory Backup

```bash
python automation.py backup --source "C:/Documents" --destination "D:/Backups"
```

## CLI Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| --source | Directory to back up | Yes |
| --destination | Backup storage directory | Yes |

## Backup Naming Convention

```text
<folder_name>_YYYYMMDD_HHMMSS.zip
```

Example:

```text
documents_20261222_153000.zip
```

## Example Output

```text
AUTOMATIC FILE BACKUP
==================================================
Source directory      : documents
Destination directory : backups

Creating ZIP backup...

BACKUP REPORT
==================================================
Backup name     : documents_20261222_153000.zip
Backup location : C:\Backups\documents_20261222_153000.zip
Backup format   : ZIP
Backup size     : 5,242,880 bytes
Backup size     : 5.00 MiB

Backup created successfully.
Original files remain unchanged.
```

## Testing

Run the complete test suite:

```bash
python -m pytest
```

Run only backup module tests:

```bash
python -m pytest tests/unit/test_backup_manager.py -v
```

## Safety Features

- Original files remain unchanged.
- Existing backups are not overwritten.
- Source and destination cannot be identical.
- Backup destinations inside the source directory are rejected.
- Symbolic links and Windows reparse points are skipped
  during directory traversal.
- Incomplete archives are removed on a best-effort basis
  when handled errors occur.

## Limitations

- Backups are created on demand.
- ZIP archives are not encrypted.
- Incremental backups are not supported.
- Automatic scheduling is not included.
- Files modified during backup may not produce a consistent
  snapshot.