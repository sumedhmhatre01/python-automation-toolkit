"""Collect system information and resource usage."""

import os
import platform
import time
from datetime import timedelta
from pathlib import Path

import psutil

GIB = 1024**3


def bytes_to_gib(value: int) -> float:
    """Convert bytes to gibibytes."""
    return round(value / GIB, 2)


def get_system_info() -> dict:
    """Return operating system and processor information."""
    return {
        "os": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
        "processor": platform.processor() or "Unknown",
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True),
    }


def get_cpu_usage() -> float:
    """Return CPU utilization percentage."""
    return psutil.cpu_percent(interval=1)


def get_memory_usage() -> dict:
    """Return current system memory usage."""
    memory = psutil.virtual_memory()

    return {
        "total": bytes_to_gib(memory.total),
        "available": bytes_to_gib(memory.available),
        "used": bytes_to_gib(memory.used),
        "percent": memory.percent,
    }


def get_disk_usage() -> dict:
    """Return storage usage for the system drive."""
    if os.name == "nt":
        system_drive = os.environ.get("SystemDrive", "C:")
        root = Path(system_drive + "\\")
    else:
        root = Path("/")

    disk = psutil.disk_usage(str(root))

    return {
        "drive": str(root),
        "total": bytes_to_gib(disk.total),
        "used": bytes_to_gib(disk.used),
        "free": bytes_to_gib(disk.free),
        "percent": disk.percent,
    }


def get_system_uptime() -> str:
    """Return system uptime in a readable format."""
    uptime_seconds = max(
        0,
        int(time.time() - psutil.boot_time()),
    )

    return str(timedelta(seconds=uptime_seconds))


def get_system_report() -> dict:
    """Collect a complete system resource report."""
    return {
        "system": get_system_info(),
        "cpu_usage": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage(),
        "uptime": get_system_uptime(),
    }
