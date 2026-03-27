"""
CLI Interface for CSV Excel Toolkit.
"""

import argparse
import sys
from pathlib import Path
from csv_toolkit.core import DataToolkit


def main():
    parser = argparse.ArgumentParser(description="CSV Excel Toolkit — Data Wizard")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # JSON Conversion
    json_p = subparsers.add_parser("to-json", help="Convert CSV to JSON")
    json_p.add_argument("input", type=str, help="Input CSV file")
    json_p.add_argument("output", type=str, help="Output JSON file")

    # Filtering
    filter_p = subparsers.add_parser("filter", help="Filter CSV rows")
    filter_p.add_argument("input", type=str, help="Input CSV file")
    filter_p.add_argument("output", type=str, help="Output CSV file")
    filter_p.add_argument("--col", required=True, help="Column name")
    filter_p.add_argument("--val", required=True, help="Value to match")

    # Stats
    stats_p = subparsers.add_parser("stats", help="Get CSV statistics")
    stats_p.add_argument("input", type=str, help="Input CSV file")

    args = parser.parse_args()

    toolkit = DataToolkit()

    try:
        if args.command == "to-json":
            toolkit.csv_to_json(Path(args.input), Path(args.output))
            print(f"Successfully converted {args.input} to {args.output}")

        elif args.command == "filter":
            count = toolkit.filter_csv(Path(args.input), Path(args.output), args.col, args.val)
            print(f"Filtered {count} rows. Saved to {args.output}")

        elif args.command == "stats":
            stats = toolkit.get_stats(Path(args.input))
            print(f"File: {args.input}")
            print(f"Rows: {stats['row_count']}")
            print(f"Columns: {', '.join(stats['columns'])}")
            
        else:
            parser.print_help()

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
