"""Data loading utilities for the e-commerce transaction project."""

"""Data loading and inspection utilities for the e-commerce transaction project."""

from pathlib import Path
from typing import Any

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATASET_PATH = PROJECT_ROOT / "dataset" / "ecommerce_transactions.csv"

EXPECTED_COLUMNS = [
    "user_id",
    "product_id",
    "category",
    "price_inr",
    "discount_pct",
    "final_price_inr",
    "payment_method",
    "purchase_date",
    "discount_amount_inr",
    "order_year",
    "order_month",
    "order_month_name",
    "order_year_month",
    "order_quarter",
    "order_day",
    "order_weekday",
    "is_weekend",
    "order_value_category",
    "discount_tier",
]


def load_dataset(dataset_path: str | Path = DEFAULT_DATASET_PATH) -> pd.DataFrame:
    """Load the source CSV and return it as a Pandas DataFrame."""
    path = Path(dataset_path)
    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Place the supplied CSV at this location."
        )

    try:
        return pd.read_csv(path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Dataset is empty: {path}") from exc
    except (OSError, pd.errors.ParserError) as exc:
        raise ValueError(f"Unable to read CSV dataset: {path}") from exc


def check_incorrect_values(df: pd.DataFrame) -> dict[str, Any]:
    """Check common range, formatting, and relationship errors."""
    issues: dict[str, int] = {}

    for column in ("price_inr", "discount_amount_inr", "final_price_inr"):
        if column in df.columns:
            numeric = pd.to_numeric(df[column], errors="coerce")
            issues[f"{column}_negative_or_non_numeric"] = int(
                ((numeric < 0) | numeric.isna()).sum()
            )

    if "discount_pct" in df.columns:
        discount = pd.to_numeric(df["discount_pct"], errors="coerce")
        issues["discount_pct_outside_0_to_100"] = int(
            ((discount < 0) | (discount > 100) | discount.isna()).sum()
        )

    if "purchase_date" in df.columns:
        dates = pd.to_datetime(df["purchase_date"], errors="coerce")
        issues["purchase_date_invalid"] = int(dates.isna().sum())

    if {"price_inr", "discount_amount_inr", "final_price_inr"} <= set(df.columns):
        price = pd.to_numeric(df["price_inr"], errors="coerce")
        discount_amount = pd.to_numeric(df["discount_amount_inr"], errors="coerce")
        final_price = pd.to_numeric(df["final_price_inr"], errors="coerce")
        expected_final = price - discount_amount
        mismatch = (
            expected_final.notna()
            & final_price.notna()
            & ~((expected_final - final_price).abs().le(0.01))
        )
        issues["final_price_not_equal_price_minus_discount"] = int(mismatch.sum())

    if "discount_pct" in df.columns and "price_inr" in df.columns:
        price = pd.to_numeric(df["price_inr"], errors="coerce")
        discount = pd.to_numeric(df["discount_pct"], errors="coerce")
        if "discount_amount_inr" in df.columns:
            discount_amount = pd.to_numeric(df["discount_amount_inr"], errors="coerce")
            expected_amount = price * discount / 100
            mismatch = (
                expected_amount.notna()
                & discount_amount.notna()
                & ~((expected_amount - discount_amount).abs().le(0.01))
            )
            issues["discount_amount_mismatch"] = int(mismatch.sum())

    for identifier in ("user_id", "product_id"):
        if identifier in df.columns:
            issues[f"{identifier}_missing"] = int(df[identifier].isna().sum())

    missing_columns = [column for column in EXPECTED_COLUMNS if column not in df.columns]

    return {
        "missing_required_columns": missing_columns,
        "issues": issues,
        "has_issue": bool(missing_columns) or any(count > 0 for count in issues.values()),
    }


def inspect_dataset(df: pd.DataFrame) -> dict[str, Any]:
    """Collect dimensions, columns, types, missing values, duplicates, and statistics."""
    missing_values = df.isna().sum()
    duplicate_count = int(df.duplicated().sum())

    return {
        "shape": {"rows": int(df.shape[0]), "columns": int(df.shape[1])},
        "first_five": df.head(5),
        "last_five": df.tail(5),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_values": missing_values.to_dict(),
        "missing_value_percent": (
            (missing_values / len(df) * 100).round(2).to_dict()
            if len(df) > 0
            else {column: 0.0 for column in df.columns}
        ),
        "duplicate_count": duplicate_count,
        "descriptive_statistics": df.describe(include="all").T,
        "incorrect_values": check_incorrect_values(df),
    }


def display_inspection(report: dict[str, Any]) -> None:
    """Print the Milestone 2 inspection results to the console."""
    print("\nDataset dimensions:")
    print(f"  Rows: {report['shape']['rows']}")
    print(f"  Columns: {report['shape']['columns']}")

    print("\nColumn names and data types:")
    for column, dtype in report["dtypes"].items():
        print(f"  {column}: {dtype}")

    print("\nMissing values:")
    for column, count in report["missing_values"].items():
        print(f"  {column}: {count}")

    print(f"\nDuplicate records: {report['duplicate_count']}")

    print("\nFirst five records:")
    print(report["first_five"].to_string(index=False))

    print("\nLast five records:")
    print(report["last_five"].to_string(index=False))

    print("\nIncorrect-value checks:")
    print(
        pd.Series(report["incorrect_values"]["issues"], name="incorrect_rows")
        .to_string()
    )
    if report["incorrect_values"]["missing_required_columns"]:
        print(
            "  Missing required columns: "
            + ", ".join(report["incorrect_values"]["missing_required_columns"])
        )

    print("\nDescriptive statistics:")
    print(report["descriptive_statistics"].to_string())


def write_inspection_report(
    df: pd.DataFrame,
    report: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Write a Markdown report containing the dataset inspection results."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    dtype_rows = "\n".join(
        f"| `{column}` | `{dtype}` |"
        for column, dtype in report["dtypes"].items()
    )
    missing_rows = "\n".join(
        f"| `{column}` | {report['missing_values'][column]} | "
        f"{report['missing_value_percent'][column]:.2f}% |"
        for column in df.columns
    )
    issue_rows = "\n".join(
        f"| `{name}` | {count} |"
        for name, count in report["incorrect_values"]["issues"].items()
    )
    missing_columns = report["incorrect_values"]["missing_required_columns"]
    missing_columns_text = (
        ", ".join(f"`{column}`" for column in missing_columns)
        if missing_columns
        else "None"
    )

    def dataframe_to_markdown(dataframe: pd.DataFrame) -> str:
        headers = [str(column) for column in dataframe.columns]
        header_row = "| " + " | ".join(headers) + " |"
        separator_row = "| " + " | ".join("---" for _ in headers) + " |"
        data_rows = []
        for _, row in dataframe.iterrows():
            values = [
                str(value).replace("|", "\\|").replace("\n", " ")
                if pd.notna(value)
                else ""
                for value in row
            ]
            data_rows.append("| " + " | ".join(values) + " |")
        return "\n".join([header_row, separator_row, *data_rows])

    content = [
        "# Data Loading and Inspection Report",
        "",
        "## Dataset Dimensions",
        "",
        f"- Rows: {report['shape']['rows']}",
        f"- Columns: {report['shape']['columns']}",
        "",
        "## Column Names and Data Types",
        "",
        "| Column | Data Type |",
        "|---|---|",
        dtype_rows,
        "",
        "## Missing Values",
        "",
        "| Column | Missing Count | Missing Percentage |",
        "|---|---:|---:|",
        missing_rows,
        "",
        "## Duplicate Records",
        "",
        f"- Duplicate rows: {report['duplicate_count']}",
        "",
        "## Incorrect Values",
        "",
        f"- Missing required columns: {missing_columns_text}",
        "",
        "| Check | Incorrect Row Count |",
        "|---|---:|",
        issue_rows or "| No value checks available | 0 |",
        "",
        "## First Five Records",
        "",
        dataframe_to_markdown(
            report["first_five"].reset_index(drop=True)
        ),
        "",
        "## Last Five Records",
        "",
        dataframe_to_markdown(
            report["last_five"].reset_index(drop=True)
        ),
        "",
        "## Descriptive Statistics",
        "",
        dataframe_to_markdown(
            report["descriptive_statistics"].reset_index()
            .rename(columns={"index": "column"})
        ),
    ]

    path.write_text("\n".join(content), encoding="utf-8")
    return path
