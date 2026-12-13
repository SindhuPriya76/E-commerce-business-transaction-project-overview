"""Exploratory and business-level analysis functions."""

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


def generate_descriptive_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Generate descriptive statistics for numeric and categorical columns."""
    if df.empty:
        return pd.DataFrame()
    return df.describe(include="all").transpose()


def calculate_missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate missing counts and percentages without changing the data."""
    counts = df.isna().sum()
    percentages = counts / len(df) * 100 if len(df) else counts.astype(float)
    return pd.DataFrame(
        {
            "missing_count": counts.astype(int),
            "missing_percentage": percentages.round(2),
        }
    )


def calculate_category_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize category transaction counts and final revenue."""
    if "category" not in df:
        return pd.DataFrame(columns=["category", "transactions", "revenue_inr"])
    revenue_column = (
        "revenue_inr"
        if "revenue_inr" in df
        else "final_price_inr"
        if "final_price_inr" in df
        else None
    )
    if revenue_column is None:
        return pd.DataFrame(
            df["category"].fillna("Unknown").value_counts()
            .rename_axis("category")
            .reset_index(name="transactions")
        ).assign(revenue_inr=np.nan)

    prepared = pd.DataFrame(
        {
            "category": df["category"].fillna("Unknown").astype(str),
            "revenue": pd.to_numeric(df[revenue_column], errors="coerce").fillna(0),
        }
    )
    return (
        prepared.groupby("category", dropna=False)
        .agg(transactions=("revenue", "size"), revenue_inr=("revenue", "sum"))
        .reset_index()
        .sort_values(["revenue_inr", "category"], ascending=[False, True])
    )


def calculate_payment_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize payment-method counts and final revenue."""
    if "payment_method" not in df:
        return pd.DataFrame(columns=["payment_method", "transactions", "revenue_inr"])

    revenue_column = (
        "revenue_inr"
        if "revenue_inr" in df
        else "final_price_inr"
        if "final_price_inr" in df
        else None
    )
    prepared = pd.DataFrame(
        {
            "payment_method": df["payment_method"].fillna("Unknown").astype(str),
            "revenue": (
                pd.to_numeric(df[revenue_column], errors="coerce").fillna(0)
                if revenue_column
                else 0.0
            ),
        }
    )
    return (
        prepared.groupby("payment_method", dropna=False)
        .agg(transactions=("revenue", "size"), revenue_inr=("revenue", "sum"))
        .reset_index()
        .sort_values(["revenue_inr", "payment_method"], ascending=[False, True])
    )


def calculate_eda_payload(df: pd.DataFrame) -> dict[str, Any]:
    """Collect all source-derived data needed for the Milestone 3 report."""
    numeric = df.select_dtypes(include=[np.number])
    return {
        "shape": {"rows": int(df.shape[0]), "columns": int(df.shape[1])},
        "column_names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing": calculate_missing_summary(df),
        "duplicate_count": int(df.duplicated().sum()),
        "descriptive_statistics": generate_descriptive_statistics(df),
        "numeric_summary": (
            numeric.describe().transpose()
            if not numeric.empty
            else pd.DataFrame()
        ),
        "category_summary": calculate_category_summary(df),
        "payment_summary": calculate_payment_summary(df),
    }


def write_eda_report(payload: dict[str, Any], output_path: str | Path) -> Path:
    """Write an auditable EDA and business-summary Markdown report."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    def frame_to_markdown(frame: pd.DataFrame, index_name: str = "item") -> str:
        if frame.empty:
            return "_No data available._"
        reset = frame.reset_index().rename(columns={"index": index_name})
        headers = [str(column) for column in reset.columns]
        lines = [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
        for _, row in reset.iterrows():
            values = [
                "" if pd.isna(value) else str(value).replace("|", "\\|")
                for value in row
            ]
            lines.append("| " + " | ".join(values) + " |")
        return "\n".join(lines)

    missing = payload["missing"].reset_index().rename(columns={"index": "column"})
    lines = [
        "# Milestone 3: Exploratory Data Analysis Report",
        "",
        "## Dataset Shape",
        "",
        f"- Rows: {payload['shape']['rows']}",
        f"- Columns: {payload['shape']['columns']}",
        f"- Duplicate rows: {payload['duplicate_count']}",
        "",
        "## Column Names and Data Types",
        "",
        "| Column | Data Type |",
        "|---|---|",
    ]
    lines.extend(
        f"| `{column}` | `{dtype}` |"
        for column, dtype in payload["dtypes"].items()
    )
    lines.extend([
        "",
        "## Missing Values",
        "",
        frame_to_markdown(missing, "column"),
        "",
        "## Numeric Descriptive Statistics",
        "",
        frame_to_markdown(payload["numeric_summary"], "column"),
        "",
        "## Category Summary",
        "",
        frame_to_markdown(payload["category_summary"], "category"),
        "",
        "## Payment Method Summary",
        "",
        frame_to_markdown(payload["payment_summary"], "payment_method"),
    ])
    path.write_text("\n".join(lines), encoding="utf-8")
    return path

