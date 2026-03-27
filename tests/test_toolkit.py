import csv
import json
from pathlib import Path
import pytest
from csv_toolkit.core import DataToolkit

@pytest.fixture
def sample_csv(tmp_path):
    path = tmp_path / "test.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age", "city"])
        writer.writeheader()
        writer.writerow({"name": "Alice", "age": "25", "city": "NYC"})
        writer.writerow({"name": "Bob", "age": "30", "city": "SF"})
        writer.writerow({"name": "Charlie", "age": "35", "city": "NYC"})
    return path

def test_csv_to_json(sample_csv, tmp_path):
    json_path = tmp_path / "test.json"
    DataToolkit.csv_to_json(sample_csv, json_path)
    
    assert json_path.exists()
    with open(json_path, "r") as f:
        data = json.load(f)
    assert len(data) == 3
    assert data[0]["name"] == "Alice"

def test_filter_csv(sample_csv, tmp_path):
    out_path = tmp_path / "filtered.csv"
    count = DataToolkit.filter_csv(sample_csv, out_path, "city", "NYC")
    
    assert count == 2
    assert out_path.exists()
    with open(out_path, "r") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2
    assert all(r["city"] == "NYC" for r in rows)

def test_get_stats(sample_csv):
    stats = DataToolkit.get_stats(sample_csv)
    assert stats["row_count"] == 3
    assert "name" in stats["columns"]
    assert len(stats["sample"]) == 3
