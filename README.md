# Sales Report Automation

A Python learning project that turns a local spreadsheet of sales into a ready-to-review report of revenue and units sold.

This portfolio version adapts a tutorial exercise in Python automation and data analysis. The original notebook used PyAutoGUI for web and mouse automation; this version focuses on a repeatable, testable local workflow.

## Features

- Reads a CSV or XLSX sales spreadsheet with Pandas.
- Calculates total revenue and total units sold.
- Validates numeric values and required columns.
- Produces a printable report or a text file ready for manual review.
- Includes a Jupyter notebook, fictional sample data and automated tests.

## Project structure

```text
sales-report-automation/
├── sales_report.py          # Command-line program and analysis functions
├── sales_analysis.ipynb    # Interactive learning notebook
├── data/sample_sales.csv   # Fictional sample sales
├── tests/test_sales_report.py
├── requirements.txt
└── .gitignore
```

## Getting started

Install Python 3.10 or newer. From the project directory on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe sales_report.py data/sample_sales.csv
```

Example result (fictional data):

```text
Revenue: BRL 1,424.90
Units sold: 11
```

To use an Excel file, place it in the ignored `private/` directory and run:

```powershell
.\.venv\Scripts\python.exe sales_report.py "private/sales.xlsx" --output "reports/sales.txt"
```

Input files must have the columns `Valor Final` (numeric total in BRL) and `Quantidade` (non-negative integer). Revenue is summed as provided; the application does not filter by date, so supply the correct reporting period.

To use the notebook, install Jupyter in your virtual environment:

```powershell
.\.venv\Scripts\python.exe -m pip install notebook
.\.venv\Scripts\python.exe -m notebook
```

Open `sales_analysis.ipynb` and select the project's Python environment.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Learning and attribution

This portfolio version is based on the automation and data-analysis learning exercise supplied by Alyssa Oliveira Cardoso. It was refactored with AI assistance to practice portable file paths, error handling, reusable functions, tests and Git. The original workflow's screen-coordinate clicks, external spreadsheet URL and fixed email recipient are not included. The sample data is fictional; no private data or automatic email delivery is included.
