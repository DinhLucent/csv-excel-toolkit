"""
CSV Excel Toolkit — Core data processing engine.

Efficiently handles CSV and Excel files for conversion and analysis.
"""

import csv
import json
from pathlib import Path
from typing import List, Dict, Any, Optional


class DataToolkit:
    """Core logic for data transformation and analysis."""

    @staticmethod
    def csv_to_json(csv_path: Path, json_path: Path, orient: str = "records") -> None:
        """Convert CSV file to JSON."""
        data = []
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def filter_csv(
        input_path: Path, 
        output_path: Path, 
        column: str, 
        value: str
    ) -> int:
        """Filter CSV rows by column value. Returns match count."""
        matches = 0
        with open(input_path, "r", encoding="utf-8") as fin:
            reader = csv.DictReader(fin)
            fieldnames = reader.fieldnames
            
            with open(output_path, "w", encoding="utf-8", newline="") as fout:
                writer = csv.DictWriter(fout, fieldnames=fieldnames)
                writer.writeheader()
                
                for row in reader:
                    if row.get(column) == value:
                        writer.writerow(row)
                        matches += 1
        return matches

    @staticmethod
    def get_stats(csv_path: Path) -> Dict[str, Any]:
        """Get basic statistics about a CSV file."""
        stats = {
            "row_count": 0,
            "columns": [],
            "sample": []
        }
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            stats["columns"] = reader.fieldnames or []
            for i, row in enumerate(reader):
                stats["row_count"] += 1
                if i < 5:
                    stats["sample"].append(row)
        return stats
