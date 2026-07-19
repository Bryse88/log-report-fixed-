import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Assert the report exists, then parse it as JSON."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_report_shape():
    """Criterion 1: /app/report.json is a JSON object with exactly the keys
    total_requests, unique_ips, and top_path."""
    report = _load()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(report.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests is the number of log lines (6)."""
    report = _load()
    assert report["total_requests"] == 6, report.get("total_requests")


def test_unique_ips():
    """Criterion 3: unique_ips is the count of distinct client IPs (3)."""
    report = _load()
    assert report["unique_ips"] == 3, report.get("unique_ips")


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    report = _load()
    assert report["top_path"] == "/index.html", report.get("top_path")
