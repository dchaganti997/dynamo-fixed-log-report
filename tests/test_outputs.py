import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "/app/report.json was not created"

    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_schema():
    """Success criterion 1: report.json is valid JSON with exactly the required keys."""
    report = load_report()

    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_request_and_ip_counts():
    """Success criterion 2: total_requests and unique_ips contain the correct values."""
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path is the most frequently requested path."""
    report = load_report()

    assert report["top_path"] == "/index.html"
