# Data Analysis Toolkit

A simple Python CLI toolkit for dataset analysis, cleaning, filtering, reporting, and visualization.

## Installation

Install the project locally:

```bash
pip install .
```

For development mode:

```bash
pip install -e .
```

## Project Structure

- `Analyzit/main.py` - CLI entry point
- `Analyzit/loader.py` - dataset loading and saving helpers
- `Analyzit/cleaner.py` - remove null values and duplicates
- `Analyzit/analyzer.py` - print dataset analysis
- `Analyzit/visualizer.py` - generate basic charts
- `Analyzit/reporter.py` - save dataset reports to a text file
- `Analyzit/utils.py` - shared helper functions
- `Analyzit/filter.py` - filter dataset rows

## Supported File Types

- `.csv`
- `.tsv`
- `.json`
- `.xlsx`
- `.xls`

## Commands

After installation, use the `analyzit` command:

### Analyze a dataset

```bash
analyzit analyze data.csv
```

### Clean a dataset

```bash
analyzit clean data.csv cleaned.csv
```

Keep null rows:

```bash
analyzit clean data.csv cleaned.csv --keep-nulls
```

Keep duplicate rows:

```bash
analyzit clean data.csv cleaned.csv --keep-duplicates
```

### Visualize a dataset

```bash
analyzit visualize data.csv --plot hist --x age --output age_hist.png
analyzit visualize data.csv --plot scatter --x age --y salary --output scatter.png
```

### Filter a dataset

```bash
analyzit filter data.csv filtered.csv --query "age > 30"
analyzit filter data.csv filtered.csv --column city --value yangon --contains
```

### Generate a report

```bash
analyzit report data.csv report.txt
```

## Requirements

Main dependencies:

```bash
matplotlib
openpyxl
pandas
```
