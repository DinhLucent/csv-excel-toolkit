"""
CSV Excel Toolkit — Core data processing engine.

Efficiently handles CSV and Excel files for conversion and analysis.
"""

import csv
import json
from pathlib import Path
from typing import List, Dict, Any, Optional, Union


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
    def excel_to_csv(excel_path: Path, csv_path: Path, sheet_name: Optional[str] = None) -> None:
        """Convert Excel (.xlsx) file to CSV format."""
        try:
            import openpyxl
        except ImportError:
            raise ImportError("Excel support requires 'openpyxl'. Run: pip install openpyxl")

        wb = openpyxl.load_workbook(excel_path, data_only=True)
        sheet = wb[sheet_name] if sheet_name else wb.active
        
        with open(csv_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            for row in sheet.iter_rows(values_only=True):
                writer.writerow(row)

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
    def search(
        input_path: Path,
        output_path: Optional[Path],
        query: str,
        case_sensitive: bool = False
    ) -> List[Dict[str, Any]]:
        """Search for a keyword across all columns. Returns matching rows."""
        results = []
        q = query if case_sensitive else query.lower()
        
        with open(input_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            
            for row in reader:
                match = False
                for val in row.values():
                    v = str(val) if case_sensitive else str(val).lower()
                    if q in v:
                        match = True
                        break
                if match:
                    results.append(row)

        if output_path:
            with open(output_path, "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(results)
                
        return results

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
