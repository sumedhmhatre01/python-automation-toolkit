from types import SimpleNamespace

from laptop_automation.system.system_monitor import (
    bytes_to_gib,
    get_cpu_usage,
    get_disk_usage,
    get_memory_usage,
    get_system_info,
    get_system_report,
    get_system_uptime,
)


def test_bytes_to_gib():
    assert bytes_to_gib(1024**3) == 1.0
    assert bytes_to_gib(0) == 0.0


def test_system_info():
    info = get_system_info()

    assert "os" in info
    assert "release" in info
    assert "architecture" in info
    assert "processor" in info
    assert "physical_cores" in info
    assert "logical_cores" in info


def test_cpu_usage(monkeypatch):
    monkeypatch.setattr(
        "psutil.cpu_percent",
        lambda interval: 35.5,
    )

    assert get_cpu_usage() == 35.5


def test_memory_usage(monkeypatch):
    memory = SimpleNamespace(
        total=16 * 1024**3,
        available=10 * 1024**3,
        used=6 * 1024**3,
        percent=37.5,
    )

    monkeypatch.setattr(
        "psutil.virtual_memory",
        lambda: memory,
    )

    result = get_memory_usage()

    assert result["total"] == 16.0
    assert result["available"] == 10.0
    assert result["used"] == 6.0
    assert result["percent"] == 37.5


def test_disk_usage(monkeypatch):
    disk = SimpleNamespace(
        total=500 * 1024**3,
        used=200 * 1024**3,
        free=300 * 1024**3,
        percent=40.0,
    )

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path: disk,
    )

    result = get_disk_usage()

    assert result["total"] == 500.0
    assert result["used"] == 200.0
    assert result["free"] == 300.0
    assert result["percent"] == 40.0


def test_system_uptime(monkeypatch):
    monkeypatch.setattr(
        "time.time",
        lambda: 10000,
    )

    monkeypatch.setattr(
        "psutil.boot_time",
        lambda: 6400,
    )

    assert get_system_uptime() == "1:00:00"


def test_system_report(monkeypatch):
    monkeypatch.setattr(
        "laptop_automation.system.system_monitor.get_cpu_usage",
        lambda: 25.0,
    )

    report = get_system_report()

    assert "system" in report
    assert "cpu_usage" in report
    assert "memory" in report
    assert "disk" in report
    assert "uptime" in report
    assert report["cpu_usage"] == 25.0
