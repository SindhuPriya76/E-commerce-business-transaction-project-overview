"""Preprocessing pipeline for the cleaned e-commerce dataset."""

from pathlib import Path
from typing import Any
from os import PathLike

import pandas as pd


def save_cleaned_dataset(
    df: pd.DataFrame,
    output_path: str | PathLike[str],
) -> Path:
    """Write the cleaned transaction dataset as CSV."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, date_format="%Y-%m-%d")
    return path


def write_cleaning_report(
    audit: dict[str, Any],
    original_rows: int,
    cleaned_rows: int,
    output_path: str | PathLike[str],
) -> Path:
    """Write an auditable Markdown cleaning report."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Data Cleaning and Preprocessing Report",
        "",
        "## Row Summary",
        "",
        f"- Original rows: {original_rows}",
        f"- Exact duplicate rows removed: {audit['duplicates_removed']}",
        f"- Cleaned rows retained: {cleaned_rows}",
        "",
        "## Documented Cleaning Decisions",
        "",
        "- Exact duplicate records were removed.",
        "- Numeric source columns were converted using coercion; malformed values became missing.",
        "- Category whitespace was trimmed and case-only variants were mapped to the first-seen spelling.",
        "- Missing categorical labels were filled with `Unknown`.",
        "- Purchase dates use a day-first policy (`DD/MM/YYYY` first), consistent with the INR/Indian business context.",
        "- `########` and similar hash-only values are preserved as placeholders in the parsing status and converted to missing datetime values.",
        "- Invalid discount percentages and negative prices are flagged but retained.",
        "- Final-price and discount-amount mismatches are flagged but source values are not modified.",
        "- Calculated date fields are derived from `purchase_date`; source date-field mismatches are reported.",
        "- IQR outliers are flagged in separate columns and are not deleted or changed.",
        "- Missing numeric business values were not invented or filled.",
        "",
        "## Category Cleaning",
        "",
        f"- Rows trimmed: {audit['category_cleaning']['trimmed_rows']}",
        f"- Case/whitespace variants merged: {audit['category_cleaning']['case_variant_merges']}",
        "",
        "## Missing Categorical Values Filled",
        "",
    ]

    for column, count in audit["missing_categorical_filled_unknown"].items():
        lines.append(f"- `{column}`: {count}")

    lines.extend([
        "",
        "## Missing Numeric Values",
        "",
        "- Malformed or missing numeric values were left missing; no median or default was invented.",
        "",
        "| Column | Missing Count Before Cleaning |",
        "|---|---:|",
    ])
    for column, count in audit["missing_numeric_before_cleaning"].items():
        lines.append(f"| `{column}` | {count} |")

    lines.extend([
        "",
        "## Date Parsing",
        "",
        f"- Hash or placeholder values: {audit['date_parsing']['hash_or_placeholder_values']}",
        f"- Invalid or missing parsed values: {audit['date_parsing']['invalid_or_missing_values']}",
        f"- Ambiguous day/month values: {audit['date_parsing']['ambiguous_day_month_values']}",
        "",
        "## Business-Value Validation",
        "",
        "| Check | Count |",
        "|---|---:|",
    ])
    for check, count in audit["business_validation"].items():
        lines.append(f"| `{check}` | {count} |")

    lines.extend([
        "",
        "## Calculated-Date Validation",
        "",
        "| Check | Count |",
        "|---|---:|",
    ])
    for check, count in audit["calculated_date_validation"].items():
        lines.append(f"| `{check}` | {count} |")

    lines.extend([
        "",
        "## Outlier Flags",
        "",
        "| Column | Outlier Count | Lower Bound | Upper Bound |",
        "|---|---:|---:|---:|",
    ])
    for column, details in audit["outliers"].items():
        lower = "N/A" if details["lower_bound"] is None else f"{details['lower_bound']:.2f}"
        upper = "N/A" if details["upper_bound"] is None else f"{details['upper_bound']:.2f}"
        lines.append(
            f"| `{column}` | {details['count']} | {lower} | {upper} |"
        )

    path.write_text("\n".join(lines), encoding="utf-8")
    return path

