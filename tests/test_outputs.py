import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def test_report_exists_and_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains valid JSON object data."""
    assert REPORT.exists(), "missing /app/report.json"
    data = load_report()
    assert isinstance(data, dict), "report must be a JSON object"


def test_report_has_exact_required_schema():
    """Criterion 2: the report has exactly total_requests, unique_ips, and top_path."""
    data = load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_total_requests_matches_log_entries():
    """Criterion 3: total_requests equals the number of non-empty log entries."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips_matches_distinct_clients():
    """Criterion 4: unique_ips equals the number of distinct client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path_matches_most_frequent_request_path():
    """Criterion 5: top_path is the most frequent HTTP request path."""
    data = load_report()
    assert data["top_path"] == "/index.html"
