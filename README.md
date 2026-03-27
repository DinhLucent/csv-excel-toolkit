# CSV Excel Toolkit

Fast, dependency-free CLI tool for processing CSV and Excel data.

## Features

- **Convert**: CSV to structured JSON.
- **Filter**: Extract rows based on column values.
- **Stats**: Quick summary of large data files.
- **Pure Python**: Minimal overhead, high performance.

## Installation

```bash
pip install -e .
```

## Usage

### Convert CSV to JSON
```bash
csv-tool to-json input.csv output.json
```

### Filter Rows
```bash
csv-tool filter input.csv filtered.csv --col city --val "New York"
```

### Get Statistics
```bash
csv-tool stats input.csv
```

## License

MIT
