# CSV Delimiter Changer

A simple Python script to change CSV file delimiters by processing files in chunks, making it efficient for large datasets.

## Features

- Process CSV files in configurable chunks (memory efficient)
- Change delimiters from any character to any other

## Requirements

- Python 3.6+
- pandas

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python3 script.py
```

This will:
- Read CSV files from `data/input/` (comma-delimited)
- Convert them to semicolon-delimited
- Save to `data/output/`
- Clean up input files after processing

### Custom Options

```bash
python3 script.py --input-delimiter "," --output-delimiter "|" --chunk-size 5000 --no-clean
```

### Available Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--input-dir` | `data/input` | Directory containing input CSV files |
| `--output-dir` | `data/output` | Directory for processed files |
| `--input-delimiter` | `,` | Current delimiter in input files |
| `--output-delimiter` | `;` | Desired delimiter for output files |
| `--chunk-size` | `1000` | Number of rows to process at once |
| `--no-clean` | `False` | Skip cleaning directories before/after processing |

## Examples

### Convert comma to pipe delimiter

```bash
python3 script.py --output-delimiter "|"
```

### Convert semicolon to comma with large chunks

```bash
python3 script.py --input-delimiter ";" --output-delimiter "," --chunk-size 10000
```

### Process without cleaning directories

```bash
python3 script.py --no-clean
```