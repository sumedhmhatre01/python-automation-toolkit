# Project 05 — Excel & CSV Automation

A Python-based data processing utility for reading, converting,
merging and cleaning Excel and CSV files through a command-line
interface.

## Features

- Read CSV and Excel (.xlsx) files
- Convert CSV to Excel
- Convert Excel to CSV
- Merge multiple files
- Remove duplicate rows
- Validate input file formats
- Validate column compatibility
- Prevent accidental output overwriting
- Command-line integration
- Automated unit testing

## Technology Stack

- Python
- pandas
- openpyxl
- pathlib
- argparse
- pytest

## Architecture

```text
CSV / Excel Input Files
          |
          v
   File Validation
          |
          v
    Read Data
          |
          v
    Merge Files
          |
          v
 Remove Duplicates
     (Optional)
          |
          v
 Export CSV / Excel
          |
          v
 Processing Report
```

## Project Structure

```text
src/laptop_automation/documents/
├── __init__.py
└── data_processor.py

tests/unit/
└── test_data_processor.py

projects/05_excel_csv_automation/
└── README.md
```

## Installation

Install the required dependencies from the repository root.

```bash
python -m pip install -r requirements.txt
```

## Usage

### CSV to Excel

```bash
python automation.py process-data --source employees.csv --output employees.xlsx
```

### Excel to CSV

```bash
python automation.py process-data --source employees.xlsx --output converted.csv
```

### Merge Multiple Files

```bash
python automation.py process-data --source file1.csv file2.csv --output merged.xlsx
```

### Remove Duplicate Rows

```bash
python automation.py process-data --source employees.csv --output cleaned.xlsx --remove-duplicates
```

### Merge Files and Remove Duplicates

```bash
python automation.py process-data --source file1.csv file2.csv --output cleaned.xlsx --remove-duplicates
```

## CLI Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| --source | One or more input files | Yes |
| --output | Output file location | Yes |
| --remove-duplicates | Remove duplicate rows | No |

## Example Output

```text
PROCESSING REPORT
==================================================
Files processed   : 2
Rows exported     : 5
Output format     : XLSX
Output location   : C:\Data\cleaned.xlsx

Data processed successfully.
Original input files remain unchanged.
```

## Testing

Run the complete test suite:

```bash
python -m pytest
```

Run only data processor tests:

```bash
python -m pytest tests/unit/test_data_processor.py -v
```

## Safety

- Original input files remain unchanged.
- Existing output files are not overwritten.
- Unsupported file formats are rejected.
- Column compatibility is validated before merging.

## Limitations

- Supports CSV and XLSX formats only.
- Reads the first worksheet of an Excel workbook.
- Input columns must match in name and order when merging.
- Imported values are treated as text.
- Original Excel formatting and formulas are not preserved.
- Duplicate detection compares complete rows.
- CSV exports should be reviewed before opening in spreadsheet
  applications when processing untrusted data.