# Python Laptop Automation Toolkit

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=flat-square)
![CLI](https://img.shields.io/badge/Interface-CLI-4B5563?style=flat-square)
![Testing](https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Projects](https://img.shields.io/badge/Automation%20Projects-6-16A34A?style=flat-square)

A modular, command-line-based Python automation toolkit designed to simplify everyday computer tasks, reduce repetitive manual work and improve productivity.

The toolkit provides six practical automation utilities covering file management, batch file renaming, duplicate file detection, system resource monitoring, Excel and CSV processing, and automated file backups through a unified command-line interface.

Built using Python with an emphasis on modular architecture, reusable components, input validation, error handling, file safety and automated testing.

---

## Table of Contents

- [Overview](#overview)
- [Automation Projects](#automation-projects)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Command-Line Interface](#command-line-interface)
- [Usage Examples](#usage-examples)
- [Automated Testing](#automated-testing)
- [Safety and Error Handling](#safety-and-error-handling)
- [Limitations](#limitations)
- [Project Documentation](#project-documentation)
- [License](#license)

---

## Overview

Python Laptop Automation Toolkit brings multiple independent automation utilities together under a single command-line interface.

Instead of maintaining separate Python scripts for individual tasks, the toolkit follows a modular architecture where each automation utility has its own implementation, business logic and unit tests.

The project demonstrates practical applications of Python in:

- File system automation
- Data processing
- System monitoring
- File compression and backup
- Command-line application development
- Exception handling and validation
- Modular software development
- Automated unit testing

---

## Automation Projects

| No. | Project | Description | Status |
|:---:|---------|-------------|:------:|
| 01 | Automatic File Organizer | Organizes files into predefined categories based on file extensions. | Implemented |
| 02 | Batch File Renamer | Renames multiple files using configurable prefixes and sequential numbering. | Implemented |
| 03 | Duplicate File Finder | Identifies duplicate files using file size comparison and SHA-256 hashing. | Implemented |
| 04 | System Resource Monitor | Displays operating system information, CPU usage, memory usage, disk usage and system uptime. | Implemented |
| 05 | Excel & CSV Automation | Converts, merges and removes duplicate rows from Excel and CSV files. | Implemented |
| 06 | Automatic File Backup | Creates timestamped ZIP backups of selected directories. | Implemented |

---

## Key Features

### 01. Automatic File Organizer

- Extension-based file categorization
- Automatic destination folder creation
- Configurable source directory
- Default Downloads directory support
- Filename conflict handling
- Dry-run preview
- User confirmation before moving files

### 02. Batch File Renamer

- Rename multiple files in a selected directory
- Custom filename prefixes
- Sequential file numbering
- Configurable number padding
- Original file extension preservation
- Filename validation
- Dry-run preview
- User confirmation before renaming

### 03. Duplicate File Finder

- Recursive directory scanning
- File size comparison
- SHA-256 content hashing
- Duplicate file grouping
- Redundant file count
- Estimated storage savings
- Read-only duplicate detection

### 04. System Resource Monitor

- Operating system information
- System architecture
- Processor information
- Physical and logical CPU core counts
- CPU utilization
- RAM utilization
- Disk storage utilization
- System uptime

### 05. Excel & CSV Automation

- Read CSV and XLSX files
- CSV to Excel conversion
- Excel to CSV conversion
- Multiple file merging
- Duplicate row removal
- Column compatibility validation
- Output overwrite protection
- Original input file preservation

### 06. Automatic File Backup

- Timestamp-based ZIP archive creation
- Recursive directory backup
- ZIP compression
- Empty subdirectory preservation
- Automatic destination directory creation
- Source and destination validation
- Existing backup overwrite protection
- ZIP64 support for large archives

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| argparse | Command-line argument parsing |
| pathlib | File and directory path management |
| shutil | File management operations |
| hashlib | SHA-256 file hashing |
| psutil | System resource monitoring |
| platform | Operating system and architecture information |
| pandas | Data processing and manipulation |
| openpyxl | Excel file reading and writing |
| zipfile | ZIP archive creation and compression |
| datetime | Timestamp generation |
| logging | Application logging |
| python-dotenv | Environment variable management |
| pytest | Automated unit testing |
| setuptools | Python package configuration |
| Git | Version control |
| GitHub | Source code hosting |

---

## System Architecture

The toolkit follows a modular architecture that separates the command-line interface, reusable core utilities and individual automation modules.

```mermaid
flowchart TD
    A[User] --> B[Command-Line Interface]
    B --> C[Argument Parser]
    C --> D[Command Handlers]

    D --> E[File Organizer]
    D --> F[Batch File Renamer]
    D --> G[Duplicate File Finder]
    D --> H[System Resource Monitor]
    D --> I[Excel and CSV Automation]
    D --> J[Automatic File Backup]

    D --> K[Shared Core Utilities]

    K --> L[Exception Handling]
    K --> M[Logging]
    K --> N[Validation]

    E --> O[Execution Results]
    F --> O
    G --> O
    H --> O
    I --> O
    J --> O

    O --> P[Terminal Output]
```

### Architecture Components

| Component | Responsibility |
|-----------|----------------|
| Entry Point | Starts the automation toolkit. |
| CLI Layer | Accepts user commands and arguments. |
| Command Handlers | Connect CLI commands with automation modules. |
| Core Utilities | Provide shared logging, exception handling and validation utilities. |
| File System Module | Handles file organization, renaming and duplicate detection. |
| System Module | Collects system information and resource usage. |
| Documents Module | Processes Excel and CSV files. |
| Backup Module | Creates compressed ZIP backups. |
| Testing Layer | Validates module functionality and expected behavior. |

---

## Repository Structure

The following structure highlights the primary implementation files and project documentation.

```text
python-laptop-automation/
│
├── automation.py
│
├── config/
│   ├── __init__.py
│   ├── default_config.py
│   └── paths.py
│
├── src/
│   └── laptop_automation/
│       │
│       ├── __init__.py
│       │
│       ├── cli/
│       │   ├── __init__.py
│       │   ├── parser.py
│       │   └── commands.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── config.py
│       │   ├── exceptions.py
│       │   ├── logger.py
│       │   ├── validators.py
│       │   └── result.py
│       │
│       ├── filesystem/
│       │   ├── __init__.py
│       │   ├── file_utils.py
│       │   ├── folder_utils.py
│       │   ├── models.py
│       │   ├── rules.py
│       │   ├── organizer.py
│       │   ├── duplicate_finder.py
│       │   │
│       │   └── batch_renamer/
│       │       ├── __init__.py
│       │       ├── models.py
│       │       ├── rules.py
│       │       ├── validator.py
│       │       └── renamer.py
│       │
│       ├── system/
│       │   ├── __init__.py
│       │   └── system_monitor.py
│       │
│       ├── documents/
│       │   ├── __init__.py
│       │   └── data_processor.py
│       │
│       └── backup/
│           ├── __init__.py
│           └── backup_manager.py
│
├── projects/
│   ├── 01_file_organizer/
│   ├── 02_batch_file_renamer/
│   ├── 03_duplicate_file_finder/
│   ├── 04_system_monitor/
│   ├── 05_excel_csv_automation/
│   └── 06_automatic_backup/
│
├── tests/
│   └── unit/
│       ├── test_core.py
│       ├── test_cli.py
│       ├── test_file_organizer.py
│       ├── test_batch_renamer.py
│       ├── test_duplicate_finder.py
│       ├── test_system_monitor.py
│       ├── test_data_processor.py
│       └── test_backup_manager.py
│
├── data/
├── logs/
│
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

---

## Prerequisites

Before running the toolkit, ensure the following are installed:

- Python 3.10 or higher
- pip
- Git
- Windows PowerShell or another compatible terminal

The toolkit has been developed using Python 3.12 on Windows.

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/sumedhmhatre01/python-laptop-automation.git
```

### Step 2: Navigate to the Project Directory

```bash
cd python-laptop-automation
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

Git Bash:

```bash
source venv/Scripts/activate
```

### Step 5: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 7: Install the Toolkit

Install the project in editable mode to make the source package and CLI entry point available.

```bash
python -m pip install -e .
```

### Step 8: Verify Installation

```bash
python automation.py version
```

Display all available commands:

```bash
python automation.py --help
```

### Development Installation

To install additional development and testing dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

---

## Command-Line Interface

The toolkit provides a unified command-line interface for executing all six automation utilities.

### General Syntax

```bash
python automation.py <command> [options]
```

Alternatively, after installing the package:

```bash
laptop-automation <command> [options]
```

### Available Commands

| Command | Description |
|---------|-------------|
| `version` | Display the toolkit version. |
| `organize-downloads` | Organize files by extension. |
| `rename-files` | Rename multiple files sequentially. |
| `find-duplicates` | Identify duplicate files using SHA-256. |
| `system-info` | Display system information and resource usage. |
| `process-data` | Process Excel and CSV files. |
| `backup` | Create a timestamped ZIP backup. |

### Command Help

Display help for a specific command using the `--help` argument.

```bash
python automation.py organize-downloads --help
```

```bash
python automation.py rename-files --help
```

```bash
python automation.py find-duplicates --help
```

```bash
python automation.py system-info --help
```

```bash
python automation.py process-data --help
```

```bash
python automation.py backup --help
```

---

## Usage Examples

The following examples assume the specified input files and directories already exist.

Replace the example paths with your own directory and file locations.

### 01. Automatic File Organizer

Preview file organization without moving files:

```bash
python automation.py organize-downloads --dry-run
```

Organize the default Downloads directory:

```bash
python automation.py organize-downloads
```

Organize a custom directory:

```bash
python automation.py organize-downloads --source "C:/TestFiles"
```

Preview a custom directory:

```bash
python automation.py organize-downloads --source "C:/TestFiles" --dry-run
```

#### Supported Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `--source` | Directory to organize. | No |
| `--dry-run` | Preview operations without moving files. | No |

---

### 02. Batch File Renamer

Preview file renaming:

```bash
python automation.py rename-files --source "C:/Photos" --prefix Vacation --dry-run
```

Execute batch renaming:

```bash
python automation.py rename-files --source "C:/Photos" --prefix Vacation
```

Use custom number padding:

```bash
python automation.py rename-files --source "C:/Photos" --prefix Vacation --padding 4
```

#### Example Transformation

| Original Filename | New Filename |
|-------------------|--------------|
| IMG_001.jpg | Vacation_001.jpg |
| IMG_002.jpg | Vacation_002.jpg |
| IMG_003.jpg | Vacation_003.jpg |
| IMG_004.jpg | Vacation_004.jpg |

#### Supported Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `--source` | Directory containing files. | Yes |
| `--prefix` | Prefix for new filenames. | Yes |
| `--padding` | Number of digits for sequential numbering. Defaults to 3. | No |
| `--dry-run` | Preview operations without renaming files. | No |

---

### 03. Duplicate File Finder

Scan a directory for duplicate files:

```bash
python automation.py find-duplicates --source "C:/Documents"
```

#### Detection Workflow

```text
Scan Directory
      |
      v
Group Files by Size
      |
      v
Calculate SHA-256 Hashes
      |
      v
Compare File Hashes
      |
      v
Group Duplicate Files
      |
      v
Generate Duplicate Report
```

#### Example Output

```text
DUPLICATE FILE REPORT
==================================================

Group 1:
  document.pdf
  backup/document_copy.pdf

Group 2:
  image.jpg
  photos/image_copy.jpg

==================================================
Duplicate groups: 2
Redundant files: 2
Redundant data: 5,242,880 bytes
Estimated savings: 5.00 MiB
No files were modified.
```

The duplicate finder reports matching files without deleting them.

#### Supported Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `--source` | Directory to scan for duplicates. | Yes |

---

### 04. System Resource Monitor

Display system information and resource utilization:

```bash
python automation.py system-info
```

#### Information Collected

| Category | Information |
|----------|-------------|
| Operating System | OS name and release |
| Architecture | System architecture |
| Processor | Processor information |
| CPU | Physical cores, logical cores and utilization |
| Memory | Total, used and available RAM |
| Storage | Total, used and free disk space |
| Uptime | Time elapsed since system startup |

#### Example Output

```text
SYSTEM RESOURCE REPORT
==================================================

SYSTEM INFORMATION
--------------------------------------------------
Operating System : Windows 11
Architecture     : AMD64
Physical Cores   : 6
Logical Cores    : 12

CPU USAGE
--------------------------------------------------
CPU Usage        : 18.5%

MEMORY USAGE
--------------------------------------------------
Total RAM        : 16.0 GiB
Used RAM         : 8.0 GiB
Available RAM    : 8.0 GiB
Memory Usage     : 50.0%

DISK USAGE
--------------------------------------------------
Drive            : C:\
Total Storage    : 500.0 GiB
Used Storage     : 200.0 GiB
Free Storage     : 300.0 GiB
Disk Usage       : 40.0%
```

The displayed values are illustrative and depend on the user's system configuration.

---

### 05. Excel & CSV Automation

#### Convert CSV to Excel

```bash
python automation.py process-data --source employees.csv --output employees.xlsx
```

#### Convert Excel to CSV

```bash
python automation.py process-data --source employees.xlsx --output converted.csv
```

#### Merge Multiple CSV Files

```bash
python automation.py process-data --source file1.csv file2.csv --output merged.xlsx
```

#### Merge CSV and Excel Files

```bash
python automation.py process-data --source employees.csv employees.xlsx --output combined.xlsx
```

#### Remove Duplicate Rows

```bash
python automation.py process-data --source employees.csv --output cleaned.csv --remove-duplicates
```

#### Merge Files and Remove Duplicate Rows

```bash
python automation.py process-data --source file1.csv file2.csv --output final.xlsx --remove-duplicates
```

#### Processing Workflow

```text
CSV / Excel Input Files
          |
          v
Validate File Formats
          |
          v
Read Input Data
          |
          v
Validate Column Compatibility
          |
          v
Merge Data
          |
          v
Remove Duplicate Rows
      (Optional)
          |
          v
Export CSV / Excel
          |
          v
Generate Processing Report
```

#### Supported Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `--source` | One or more input CSV or XLSX files. | Yes |
| `--output` | Output file path. | Yes |
| `--remove-duplicates` | Remove duplicate rows before exporting. | No |

---

### 06. Automatic File Backup

Create a timestamped ZIP backup of a directory:

```bash
python automation.py backup --source "C:/Documents" --destination "D:/Backups"
```

Create a backup using relative paths:

```bash
python automation.py backup --source documents --destination backups
```

#### Backup Naming Convention

```text
<folder_name>_YYYYMMDD_HHMMSS.zip
```

Example:

```text
documents_20261222_153000.zip
```

#### Backup Structure

```text
documents/
├── employees.csv
├── notes.txt
└── reports/
    └── monthly_report.xlsx

backups/
└── documents_20261222_153000.zip
```

#### Backup Workflow

```text
Select Source Directory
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

#### Supported Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `--source` | Source directory to back up. | Yes |
| `--destination` | Directory for storing ZIP backups. | Yes |

---

## Automated Testing

The toolkit uses pytest to validate individual automation modules, command-line behavior, input validation and error handling.

### Install Testing Dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### Run All Tests

```bash
python -m pytest
```

### Run Tests with Detailed Output

```bash
python -m pytest -v
```

### Run Individual Test Modules

| Module | Test Command |
|--------|--------------|
| Core Utilities | `python -m pytest tests/unit/test_core.py` |
| Command-Line Interface | `python -m pytest tests/unit/test_cli.py` |
| File Organizer | `python -m pytest tests/unit/test_file_organizer.py` |
| Batch File Renamer | `python -m pytest tests/unit/test_batch_renamer.py` |
| Duplicate File Finder | `python -m pytest tests/unit/test_duplicate_finder.py` |
| System Resource Monitor | `python -m pytest tests/unit/test_system_monitor.py` |
| Excel & CSV Automation | `python -m pytest tests/unit/test_data_processor.py` |
| Automatic File Backup | `python -m pytest tests/unit/test_backup_manager.py` |

### Generate Test Coverage Report

```bash
python -m pytest --cov=laptop_automation --cov-report=term-missing
```

### Testing Areas

- File and directory validation
- File organization logic
- Batch renaming operations
- Duplicate file detection
- SHA-256 hashing
- System resource information
- CSV and Excel processing
- Duplicate row removal
- ZIP archive creation
- Existing file overwrite protection
- Exception handling
- CLI behavior
- Dry-run functionality

---

## Safety and Error Handling

The toolkit incorporates multiple safeguards to reduce the risk of accidental file modification and data loss.

| Safety Feature | Description |
|----------------|-------------|
| Dry-Run Mode | Preview file organization and renaming operations before execution. |
| User Confirmation | Request confirmation before moving or renaming files. |
| Input Validation | Validate directories, filenames and supported file formats. |
| Overwrite Protection | Prevent existing data export files and backup archives from being overwritten. |
| Read-Only Scanning | Detect duplicate files without deleting them. |
| Backup Path Validation | Prevent backups from being created inside the source directory. |
| Original Data Preservation | Preserve input files during data processing and backup creation. |
| Exception Handling | Handle expected validation and file operation errors. |
| Logging | Record selected application events and errors. |

### Recommended Practices

- Use dry-run mode before organizing or renaming important files.
- Test automation commands on temporary directories first.
- Maintain independent backups of important files.
- Verify ZIP archive contents before relying on a backup.
- Use trusted CSV and Excel input files.
- Avoid committing personal files, credentials and generated backups.
- Review command output before continuing with file modifications.

---

## Limitations

### File Management

- File organization is based on supported file extensions.
- The file organizer and batch renamer operate on the selected directory.
- File movement and renaming operations do not provide automatic transactional rollback.
- Duplicate file detection does not automatically delete matching files.
- Estimated duplicate storage savings may differ from actual recoverable disk space.

### System Monitoring

- System monitoring provides a point-in-time resource usage report.
- Continuous background monitoring is not included.

### Excel and CSV Processing

- Only CSV and XLSX formats are supported.
- Only the first Excel worksheet is read.
- Input files must have matching column names and column order when merging.
- Imported values are treated as text.
- Original Excel formatting and formulas are not preserved.
- Duplicate detection compares complete rows.
- Large datasets may require significant memory.
- CSV files containing untrusted formula-like values should be reviewed before opening in spreadsheet applications.

### Backup Automation

- Backups are created on demand.
- Automatic scheduling is not included.
- Incremental and differential backups are not supported.
- ZIP archives are not encrypted.
- Symbolic links and Windows reparse points are skipped during directory traversal.
- Files modified during backup may not produce a consistent snapshot.

---

## Project Documentation

Each automation project includes separate documentation describing its functionality and usage.

| No. | Project | Documentation |
|:---:|---------|---------------|
| 01 | Automatic File Organizer | [View README](projects/01_file_organizer/README.md) |
| 02 | Batch File Renamer | [View README](projects/02_batch_file_renamer/README.md) |
| 03 | Duplicate File Finder | [View README](projects/03_duplicate_file_finder/README.md) |
| 04 | System Resource Monitor | [View README](projects/04_system_monitor/README.md) |
| 05 | Excel & CSV Automation | [View README](projects/05_excel_csv_automation/README.md) |
| 06 | Automatic File Backup | [View README](projects/06_automatic_backup/README.md) |

---

## Dependencies

### Runtime Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| python-dotenv | >=1.0,<2.0 | Environment variable management |
| psutil | >=6.0,<8.0 | System resource monitoring |
| pandas | >=2.2,<3.0 | Data processing |
| openpyxl | >=3.1,<4.0 | Excel file operations |

### Development Dependencies

| Package | Purpose |
|---------|---------|
| pytest | Automated testing |
| pytest-cov | Test coverage reporting |
| ruff | Code linting |
| black | Code formatting |
| mypy | Static type checking |

Dependencies are managed through:

- `requirements.txt`
- `requirements-dev.txt`
- `pyproject.toml`

---

## Software Engineering Practices

The project demonstrates the following software engineering concepts:

- Modular programming
- Separation of concerns
- Reusable functions and components
- Python package structure
- Command-line application development
- Type annotations
- Custom exception handling
- Input validation
- Application logging
- Automated unit testing
- Dependency management
- Virtual environment management
- Version control
- Technical documentation
