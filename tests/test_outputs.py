import json
import re
from collections import Counter
from pathlib import Path


def _expected_from_log():
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top = paths.most_common(1)[0][0]
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top,
    }


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    path = Path("/app/report.json")
    assert path.exists(), "missing /app/report.json"
    json.loads(path.read_text())


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty lines in /app/access.log."""
    data = json.loads(Path("/app/report.json").read_text())
    expected = _expected_from_log()
    assert data["total_requests"] == expected["total_requests"]


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in /app/access.log."""
    data = json.loads(Path("/app/report.json").read_text())
    expected = _expected_from_log()
    assert data["unique_ips"] == expected["unique_ips"]


def test_top_path():
    """Criterion 4: top_path equals the most frequent request path (tie-break: first appearance)."""
    data = json.loads(Path("/app/report.json").read_text())
    expected = _expected_from_log()
    assert data["top_path"] == expected["top_path"]
