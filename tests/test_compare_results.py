import json
import pytest
import sys
import os

# Add scripts directory to sys.path to import compare_results
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scripts')))
import compare_results

def test_load_result(tmp_path):
    mock_data = {
        "board": {
            "board": "Test Board",
            "isa": "rv64gcv",
            "cores": 4,
            "ram_gb": 8
        },
        "timestamp": "2025-03-01T14:22:00",
        "benchmarks": [
            {
                "bench_id": "cpu",
                "score": 100.0,
                "passed": True
            },
            {
                "score": 50.0
            }
        ]
    }
    file_path = tmp_path / "result.json"
    file_path.write_text(json.dumps(mock_data))

    result = compare_results.load_result(file_path)

    assert result["file"] == "result.json"
    assert result["board"] == "Test Board"
    assert result["isa"] == "rv64gcv"
    assert result["cores"] == 4
    assert result["ram_gb"] == 8
    assert result["ts"] == "2025-03-01"
    assert "cpu" in result["benches"]
    assert result["benches"]["cpu"]["score"] == 100.0
    # second benchmark has no bench_id, so it shouldn't be in bench_map

def test_load_result_missing_fields(tmp_path):
    mock_data = {}
    file_path = tmp_path / "empty.json"
    file_path.write_text(json.dumps(mock_data))

    result = compare_results.load_result(file_path)

    assert result["file"] == "empty.json"
    assert result["board"] == "?"
    assert result["isa"] == "?"
    assert result["cores"] == "?"
    assert result["ram_gb"] == "?"
    assert result["ts"] == "?"
    assert result["benches"] == {}

def test_all_bench_ids():
    records = [
        {"benches": {"cpu": {}, "memory": {}}},
        {"benches": {"memory": {}, "ai": {}}}
    ]
    ids = compare_results.all_bench_ids(records)
    assert ids == ["cpu", "memory", "ai"]

def test_fmt():
    assert compare_results.fmt(None) == "—"
    assert compare_results.fmt(3.14159, precision=2) == "3.14"
    assert compare_results.fmt(3.14159) == "3.1"
    assert compare_results.fmt(42) == "42"
    assert compare_results.fmt("test") == "test"

def test_compare_terminal(capsys):
    records = [
        {
            "board": "Board1",
            "isa": "rv64gc",
            "cores": 4,
            "ram_gb": 8,
            "ts": "2025-01-01",
            "benches": {
                "cpu": {"passed": True, "score": 100.0, "metrics": [{"name": "m1", "value": 10.0, "unit": "pts"}]}
            }
        },
        {
            "board": "Board2",
            "isa": "rv64gcv",
            "cores": 8,
            "ram_gb": 16,
            "ts": "2025-01-02",
            "benches": {
                "cpu": {"passed": False},
                "memory": {"passed": True, "score": 200.0, "metrics": [{"name": "m1", "value": 20.0, "unit": "pts"}]}
            }
        }
    ]
    compare_results.compare_terminal(records)
    captured = capsys.readouterr()

    assert "Board1" in captured.out
    assert "Board2" in captured.out
    assert "CPU" in captured.out
    assert "MEMORY" in captured.out
    assert "TOTAL" in captured.out
    assert "100.0" in captured.out
    assert "200.0" in captured.out
    assert "Per-metric Comparison" in captured.out

def test_compare_csv(capsys):
    records = [
        {
            "board": "Board1",
            "isa": "rv64gc",
            "cores": 4,
            "ram_gb": 8,
            "ts": "2025-01-01",
            "benches": {
                "cpu": {"passed": True, "score": 100.0, "score_unit": "pts"}
            }
        },
        {
            "board": "Board2",
            "isa": "rv64gcv",
            "cores": 8,
            "ram_gb": 16,
            "ts": "2025-01-02",
            "benches": {
                "memory": {"passed": True, "score": 200.0, "score_unit": "MB/s"}
            }
        }
    ]
    compare_results.compare_csv(records)
    captured = capsys.readouterr()

    assert "board,isa,cores,ram_gb,timestamp,cpu_score,cpu_unit,memory_score,memory_unit,total_score" in captured.out
    assert "Board1,rv64gc,4,8,2025-01-01,100.0,pts,,,100.0" in captured.out
    assert "Board2,rv64gcv,8,16,2025-01-02,,,200.0,MB/s,200.0" in captured.out
