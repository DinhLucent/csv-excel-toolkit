# csv-excel-toolkit

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Excel](https://img.shields.io/badge/Excel-openpyxl-green?logo=microsoftexcel)
![License](https://img.shields.io/badge/License-MIT-green)

A professional data utility for clinical informatics. It provides a robust, zero-fuss toolkit for converting, filtering, and searching through clinical tabular data (CSV and Excel formats). Perfect for researchers and healthcare IT professionals who need to mangle large datasets without heavy database infrastructure.

## Key Features

- **Excel to CSV Conversion**: Seamlessly transform `.xlsx` workbooks into standard CSV files with high fidelity via `openpyxl`.
- **Global Keyword Search**: Search for clinical terms, patient IDs, or medical codes across all columns simultaneously.
- **JSON Transformation**: Export records to indented JSON for integration with modern web APIs or frontend dashboards.
- **Targeted Filtering**: Isolate specific cohorts using column-value matching.
- **File Statistics**: Quick insight into row counts, column schemas, and data samples.

## Quick Start

### Basic CLI usage

```bash
# Convert Excel research data to CSV
python -m csv_toolkit.cli excel-to-csv patients.xlsx patients.csv

# Search for all records containing "Glucose"
python -m csv_toolkit.cli search clinical_data.csv "Glucose" --output matches.csv

# Convert filtered results to JSON
python -m csv_toolkit.cli to-json matches.csv analysis.json
```

## How it works — module by module

### `csv_toolkit/core.py` — The Data Engine

Provides the `DataToolkit` object which encapsulates all transformation logic. It handles the `openpyxl` interface for Excel files and the dictionary-based mapping for JSON exports.

### `csv_toolkit/cli.py` — The Data Wizard

A polished command-line interface with sub-command support. It provides user-friendly feedback, error handling, and formatting for data summaries.

## Project Structure

```
csv-excel-toolkit/
├── csv_toolkit/            # Core Package
│   ├── core.py             # Transformation Logic
│   └── cli.py              # CLI Interface
├── tests/                  # Verification Suite
│   └── test_toolkit.py     # End-to-end tests
├── requirements.txt        # Dependencies (openpyxl)
├── LICENSE
└── README.md
```

## Installation

```bash
git clone https://github.com/DinhLucent/csv-excel-toolkit.git
cd csv-excel-toolkit
pip install -r requirements.txt
```

## Running Tests

The test suite verifies CSV parsing, JSON conversion, and filtering accuracy.

```bash
python -m pytest tests/test_toolkit.py -v
```

## License

MIT License — see [LICENSE](LICENSE)

---
Built by [DinhLucent](https://github.com/DinhLucent)
