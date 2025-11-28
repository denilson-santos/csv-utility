# CSV Utility Tool

A simple Python utility to work with large CSV files efficiently. Change delimiters, split large files, or both - all while processing in memory-efficient chunks.

## Features

- 🚀 **Change delimiters** - Convert between any delimiter characters (`,`, `;`, `|`, `\t`, etc.)
- ✂️ **Split large files** - Break down massive CSVs into smaller, manageable parts
- 💾 **Memory efficient** - Process files of any size using configurable chunks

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

### Quick Start Examples

```bash
# Change delimiter from comma to pipe
python3 script.py --output-delimiter "|"

# Split large file into 1 million row chunks
python3 script.py --split-rows 1000000

# Change delimiter AND split
python3 script.py --output-delimiter ";" --split-rows 500000

# Custom input delimiter + split
python3 script.py --input-delimiter ";" --split-rows 100000
```

### Available Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--input-dir` | `data/input` | Directory containing input CSV files |
| `--output-dir` | `data/output` | Directory for processed files |
| `--input-delimiter` | `,` | Current delimiter in input files |
| `--output-delimiter` | `None` | Desired delimiter (required for delimiter change) |
| `--split-rows` | `None` | Split files into parts with N rows each |
| `--chunk-size` | `1000` | Number of rows to process at once (performance tuning) |
| `--no-clean` | `False` | Keep input files after processing |