import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _ground_truth():
    """Recompute expected values from the real log at verify time (not hardcoded)."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def _load_report():
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """Criterion 0 (output contract): /app/report.json exists and is a JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load_report()
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_exact_keys():
    """Output contract: object has exactly the three required keys, no more, no less."""
    data = _load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys must be exactly the three required; got {sorted(data.keys())}"
    )


def test_total_requests():
    """Criterion 1: total_requests equals the number of non-empty request lines."""
    expected_total, _, _ = _ground_truth()
    data = _load_report()
    assert data["total_requests"] == expected_total, (
        f"total_requests expected {expected_total}, got {data['total_requests']!r}"
    )


def test_unique_ips():
    """Criterion 2: unique_ips equals the count of distinct client IPs."""
    _, expected_ips, _ = _ground_truth()
    data = _load_report()
    assert data["unique_ips"] == expected_ips, (
        f"unique_ips expected {expected_ips}, got {data['unique_ips']!r}"
    )


def test_top_path():
    """Criterion 3: top_path is the single most-requested path."""
    _, _, expected_top = _ground_truth()
    data = _load_report()
    assert data["top_path"] == expected_top, (
        f"top_path expected {expected_top!r}, got {data['top_path']!r}"
    )
