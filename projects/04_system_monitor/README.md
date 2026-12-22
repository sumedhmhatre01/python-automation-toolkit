# Project 04 — System Resource Monitor

A Python-based system monitoring utility that retrieves operating
system information, hardware details and current resource usage
through a command-line interface.

## Features

- Operating system information
- System architecture detection
- Processor information
- Physical and logical CPU core count
- CPU utilization monitoring
- RAM usage analysis
- System drive storage analysis
- System uptime calculation
- Command-line integration
- Automated unit testing

## Technology Stack

- Python
- psutil
- platform
- pathlib
- datetime
- pytest

## Architecture

```text
CLI Command
     |
     v
System Monitor
     |
     ├── System Information
     ├── CPU Usage
     ├── Memory Usage
     ├── Disk Usage
     └── System Uptime
              |
              v
      System Resource Report
```

## Project Structure

```text
src/laptop_automation/system/
├── __init__.py
└── system_monitor.py

tests/unit/
└── test_system_monitor.py

projects/04_system_monitor/
└── README.md
```

## Installation

Install the required dependencies from the repository root.

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python automation.py system-info
```

## Example Output

```text
SYSTEM RESOURCE REPORT
==================================================

SYSTEM INFORMATION
--------------------------------------------------
Operating System : Windows 11
Architecture     : AMD64
Processor        : Intel64 Family 6
Physical Cores   : 4
Logical Cores    : 8
System Uptime    : 2:15:30

CPU USAGE
--------------------------------------------------
CPU Usage        : 18.5%

MEMORY USAGE
--------------------------------------------------
Total RAM        : 16.0 GiB
Used RAM         : 6.5 GiB
Available RAM    : 9.5 GiB
Memory Usage     : 40.6%

DISK USAGE
--------------------------------------------------
Drive            : C:\
Total Storage    : 476.0 GiB
Used Storage     : 200.0 GiB
Free Storage     : 276.0 GiB
Disk Usage       : 42.0%

==================================================
System report generated successfully.
```

## Testing

Run all automated tests:

```bash
python -m pytest
```

Run only system monitor tests:

```bash
python -m pytest tests/unit/test_system_monitor.py -v
```

## Safety

This module performs read-only system monitoring.

- No process termination
- No system configuration changes
- No file modification
- No application control
- No transmission of system information

## Limitations

- Generates a snapshot rather than continuous monitoring.
- Reports storage usage for the system drive only.
- Hardware information availability depends on the platform.