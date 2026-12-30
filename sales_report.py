"""Generate a sales report from a local CSV or Excel file."""

import argparse
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class SalesSummary:
    revenue: Decimal
    units: int


def load_sales(path: Path) -> pd.DataFrame:
    """Load a spreadsheet while preserving the original numeric strings."""
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path, dtype=str)
    if suffix == ".xlsx":
        return pd.read_excel(path, dtype=str)
    raise ValueError("Use a .csv or .xlsx file.")


def _decimal(value: object, column: str, row_number: int) -> Decimal:
    try:
        result = Decimal(str(value).strip())
    except InvalidOperation as exc:
        raise ValueError(f"Invalid {column} in spreadsheet row {row_number}.") from exc
    if not result.is_finite():
        raise ValueError(f"Missing or invalid {column} in spreadsheet row {row_number}.")
    return result


def calculate_summary(table: pd.DataFrame) -> SalesSummary:
    required = ("Valor Final", "Quantidade")
    missing = [column for column in required if column not in table.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))

    revenue = Decimal("0")
    units = 0

    for row_number, (value, quantity) in enumerate(
        table[list(required)].itertuples(index=False, name=None), start=2
    ):
        revenue += _decimal(value, "Valor Final", row_number)
        count = _decimal(quantity, "Quantidade", row_number)
        if count < 0 or count != count.to_integral_value():
            raise ValueError(f"Quantidade must be a non-negative integer in row {row_number}.")
        units += int(count)

    return SalesSummary(revenue=revenue, units=units)


def format_report(summary: SalesSummary) -> str:
    """Create a text report for manual review and optional emailing."""
    return (
        "Subject: Sales Report\n\n"
        "Hello,\n\n"
        "Please find the sales summary below.\n\n"
        f"Revenue: BRL {summary.revenue:,.2f}\n"
        f"Units sold: {summary.units:,}\n\n"
        "Kind regards\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Local CSV or XLSX file.")
    parser.add_argument("--output", type=Path, help="Optional text file for the generated report.")
    args = parser.parse_args()
    try:
        summary = calculate_summary(load_sales(args.input))
        report = format_report(summary)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(report, encoding="utf-8")
        print(report, end="")
    except (OSError, ValueError, ImportError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
