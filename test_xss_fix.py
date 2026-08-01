import pathlib
from scripts.report_generator import generate_html_report

if __name__ == "__main__":
    board_info = {
        "board": "<script>alert('xss-board')</script>",
        "isa": "<script>alert('xss-isa')</script>",
        "cores": "<script>alert('xss-cores')</script>",
        "ram_gb": "<script>alert('xss-ram')</script>",
        "kernel": "<script>alert('xss-kernel')</script>",
        "os": "<script>alert('xss-os')</script>",
        "has_rvv": True,
    }

    bench_results = [
        {
            "bench_id": "cpu",
            "bench_name": "<script>alert('xss-bench-name')</script>",
            "passed": True,
            "score": 100.0,
            "score_unit": "<script>alert('xss-score-unit')</script>",
            "duration_sec": 1.0,
            "metrics": [
                {
                    "name": "<script>alert('xss-metric-name')</script>",
                    "value": "<script>alert('xss-metric-value')</script>",
                    "unit": "<script>alert('xss-metric-unit')</script>",
                    "desc": "<script>alert('xss-metric-desc')</script>"
                }
            ]
        },
        {
            "bench_id": "memory",
            "bench_name": "Memory Test",
            "passed": False,
            "score": 0.0,
            "score_unit": "MB/s",
            "duration_sec": 0.5,
            "error": "<script>alert('xss-error')</script>"
        }
    ]

    out_path = pathlib.Path("test_output.html")
    generate_html_report(board_info, bench_results, out_path)

    output = out_path.read_text()
    assert "<script>alert" not in output, "XSS vulnerability found!"
    assert "&lt;script&gt;alert" in output, "XSS vulnerability not escaped!"
    print("Test passed: XSS payload was escaped.")
