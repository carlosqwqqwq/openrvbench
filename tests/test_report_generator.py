import pytest
import pathlib
import sys
import os

# Ensure the root directory is in sys.path to import the scripts module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scripts.report_generator import generate_html_report

def test_generate_html_report(tmp_path):
    board_info = {
        "board": "TestBoard 9000",
        "isa": "rv64gcv",
        "cores": 4,
        "ram_gb": 8,
        "kernel": "Linux 6.1",
        "os": "Ubuntu 22.04",
        "has_rvv": True,
    }

    bench_results = [
        {
            "bench_id": "cpu",
            "bench_name": "CPU Stress",
            "passed": True,
            "score": 1500.5,
            "score_unit": "pts",
            "duration_sec": 10.2,
            "metrics": [
                {"name": "mips_score", "value": 1000.0, "unit": "MIPS", "desc": "Millions of Instructions Per Second"},
                {"name": "is_fast", "value": True, "unit": "", "desc": "Just a bool"}
            ]
        },
        {
            "bench_id": "memory",
            "bench_name": "Memory Bandwidth",
            "passed": False,
            "score": 0.0,
            "score_unit": "MB/s",
            "duration_sec": 2.5,
            "error": "Segmentation fault",
            "metrics": []
        }
    ]

    output_file = tmp_path / "report.html"

    returned_path = generate_html_report(board_info, bench_results, output_file)

    assert returned_path == output_file
    assert output_file.exists()

    html_content = output_file.read_text(encoding="utf-8")

    # Check board info is in HTML
    assert "TestBoard 9000" in html_content
    assert "rv64gcv" in html_content
    assert "✓ RVV" in html_content

    # Check benchmarks are in HTML
    assert "CPU Stress" in html_content
    assert "1500.5" in html_content
    assert "Memory Bandwidth" in html_content
    assert "FAIL" in html_content
    assert "Segmentation fault" in html_content

    # Check metrics are in HTML
    assert "Mips Score" in html_content # "mips_score".replace("_", " ").title() -> "Mips Score"
    assert "1000.00" in html_content
    assert "Millions of Instructions Per Second" in html_content

    # Check bool metric is hidden
    assert "Just a bool" not in html_content
