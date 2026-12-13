"""Business-level grouping helpers for e-commerce transaction analysis."""

from pathlib import Path
from typing import Any

import pandas as pd


def _revenue_series(df: pd.DataFrame) -> pd.Series:
    if "revenue_inr" in df:
        column = "revenue_inr"
    elif "final_price_inr" in df:
        column = "final_price_inr"
    else:
        raise ValueError(
            "Business analysis requires revenue_inr or final_price_inr."
        )
    return pd.to_numeric(df[column], errors="coerce").fillna(0)


def summarize_by(df: pd.DataFrame, group_column: str) -> pd.DataFrame:
    """Aggregate transaction count and revenue by a categorical/time column."""
    if group_column not in df:
        return pd.DataFrame(
            columns=[group_column, "transactions", "revenue_inr"]
        )
    prepared = pd.DataFrame(
        {
            group_column: df[group_column].fillna("Unknown").astype(str),
            "revenue_inr": _revenue_series(df),
        }
    )
    return (
        prepared.groupby(group_column, dropna=False)
        .agg(transactions=("revenue_inr", "size"), revenue_inr=("revenue_inr", "sum"))
        .reset_index()
        .sort_values(["revenue_inr", group_column], ascending=[False, True])
    )


def summarize_discount_effect(df: pd.DataFrame) -> pd.DataFrame:
    """Compare transactions and revenue by discount tier or discount percentage."""
    group_column = "discount_tier" if "discount_tier" in df else "discount_pct"
    if group_column not in df:
        return pd.DataFrame(
            columns=[group_column, "transactions", "revenue_inr"]
        )
    return summarize_by(df, group_column)


def summarize_order_values(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize transactions and revenue by order-value category."""
    return summarize_by(df, "order_value_category")

