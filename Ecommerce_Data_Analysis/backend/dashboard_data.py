"""Export processed e-commerce data to JSON for the browser dashboard."""

import json
from pathlib import Path
from typing import Any

import pandas as pd

from kpi_calculation import add_revenue_column, calculate_all_kpis


def _sum_by(df: pd.DataFrame, column: str) -> list[dict[str, Any]]:
    if column not in df or "revenue_inr" not in df:
        return []
    grouped = (
        df.assign(group=df[column].fillna("Unknown"))
        .groupby("group", dropna=False)["revenue_inr"]
        .sum()
        .sort_values(ascending=False)
    )
    return [
        {"label": str(label), "revenue": round(float(value), 2)}
        for label, value in grouped.items()
    ]


def _count_by(df: pd.DataFrame, column: str) -> list[dict[str, Any]]:
    if column not in df:
        return []
    counts = df[column].fillna("Unknown").value_counts().sort_values(ascending=False)
    return [
        {"label": str(label), "count": int(count)}
        for label, count in counts.items()
    ]


def _binned_count(series: pd.Series, bins: list[float], labels: list[str]) -> list[dict[str, Any]]:
    numeric = pd.to_numeric(series, errors="coerce").dropna()
    if numeric.empty:
        return [{"label": label, "count": 0} for label in labels]
    grouped = pd.cut(numeric, bins=bins, labels=labels, include_lowest=True)
    counts = grouped.value_counts().sort_index()
    return [
        {"label": str(label), "count": int(counts.get(label, 0))}
        for label in labels
    ]


def build_dashboard_payload(df: pd.DataFrame) -> dict[str, Any]:
    """Build the complete data payload consumed by the frontend."""
    prepared = add_revenue_column(df)
    kpis = calculate_all_kpis(prepared)

    monthly = kpis["monthly_revenue"]
    monthly_data = [
        {"month": str(month), "revenue": round(float(revenue), 2)}
        for month, revenue in monthly.items()
    ]

    year_data = [
        {"year": str(year), "revenue": round(float(revenue), 2)}
        for year, revenue in kpis["year_revenue"].items()
    ]
    quarter_data = [
        {"quarter": str(quarter), "revenue": round(float(revenue), 2)}
        for quarter, revenue in kpis["quarter_revenue"].items()
    ]
    weekday_data = [
        {"weekday": str(weekday), "revenue": round(float(revenue), 2)}
        for weekday, revenue in kpis["weekday_revenue_by_day"].items()
    ]

    categories = _sum_by(prepared, "category")
    payments = _sum_by(prepared, "payment_method")
    payment_counts = _count_by(prepared, "payment_method")

    discount_pct = prepared["discount_pct"] if "discount_pct" in prepared else pd.Series(dtype="float64")
    discount_distribution = _binned_count(
        discount_pct,
        [-float("inf"), 0, 10, 20, 30, 50, float("inf")],
        ["0%", "0-10%", "10-20%", "20-30%", "30-50%", ">50%"],
    )
    discount_tiers = _sum_by(prepared, "discount_tier") if "discount_tier" in prepared else []

    order_values = prepared["revenue_inr"]
    order_distribution = _binned_count(
        order_values,
        [-float("inf"), 500, 1000, 2500, 5000, float("inf")],
        ["Under INR 500", "INR 500-1K", "INR 1K-2.5K", "INR 2.5K-5K", "Above INR 5K"],
    )

    customer_counts = (
        prepared["user_id"].fillna("Unknown").value_counts()
        if "user_id" in prepared
        else pd.Series(dtype="int64")
    )
    repeat_customers = int((customer_counts > 1).sum())
    top_customers = [
        {"customer": str(customer), "transactions": int(count)}
        for customer, count in customer_counts.head(10).items()
    ]
    customer_revenue = (
        prepared.assign(user=df["user_id"].fillna("Unknown"))
        .groupby("user", dropna=False)["revenue_inr"]
        .sum()
        .sort_values(ascending=False)
        if "user_id" in prepared
        else pd.Series(dtype="float64")
    )
    top_customer_revenue = [
        {"customer": str(customer), "revenue": round(float(revenue), 2)}
        for customer, revenue in customer_revenue.head(10).items()
    ]

    weekend_revenue = kpis["weekend_revenue"]
    weekday_revenue = kpis["weekday_revenue"]

    years_months: list[dict[str, Any]] = []
    if "order_year" in prepared:
        year_values = sorted(
            int(value)
            for value in pd.to_numeric(prepared["order_year"], errors="coerce").dropna().unique()
        )
    else:
        dates = pd.to_datetime(prepared["purchase_date"], errors="coerce") if "purchase_date" in prepared else pd.Series(dtype="datetime64[ns]")
        year_values = sorted(int(value) for value in dates.dt.year.dropna().unique())

    for year in year_values:
        years_months.append({"year": year, "months": sorted(set(
            str(month)
            for month in prepared["order_year_month"].dropna().unique()
            if str(month).startswith(str(year) + "-")
        ))})

    transaction_columns = [
        "category",
        "payment_method",
        "order_year",
        "order_month",
        "order_month_name",
        "order_year_month",
        "order_quarter",
        "order_weekday",
        "is_weekend",
        "order_value_category",
        "discount_tier",
        "discount_pct",
        "discount_amount_inr",
        "revenue_inr",
        "user_id",
    ]
    transaction_frame = prepared[
        [column for column in transaction_columns if column in prepared.columns]
    ].copy()
    transactions = []
    for record in transaction_frame.to_dict(orient="records"):
        clean_record = {}
        for key, value in record.items():
            if pd.isna(value):
                clean_record[key] = None
            elif hasattr(value, "item"):
                clean_record[key] = value.item()
            else:
                clean_record[key] = value
        transactions.append(clean_record)

    return {
        "transactions": transactions,
        "kpis": {
            "total_transactions": kpis["total_transactions"],
            "total_revenue": round(kpis["total_revenue"], 2),
            "average_order_value": round(kpis["average_order_value"], 2),
            "total_discount_amount": round(kpis["total_discount_amount"], 2),
            "average_discount_percentage": round(kpis["average_discount_percentage"], 2),
            "total_unique_customers": kpis["total_unique_customers"],
            "total_unique_products": kpis["total_unique_products"],
            "highest_revenue_category": kpis["highest_revenue_category"],
            "highest_revenue_category_value": round(kpis["highest_revenue_category_value"], 2),
            "most_used_payment_method": kpis["most_used_payment_method"],
        },
        "monthly": monthly_data,
        "yearly": year_data,
        "quarterly": quarter_data,
        "weekday": weekday_data,
        "categories": categories,
        "discount_tiers": discount_tiers,
        "payment_methods": payment_counts,
        "payment_method_revenue": payments,
        "discount_distribution": discount_distribution,
        "order_value_distribution": order_distribution,
        "customers": {
            "unique_customers": kpis["total_unique_customers"],
            "repeat_customers": repeat_customers,
            "top_customers": top_customers,
            "top_customer_revenue": top_customer_revenue,
        },
        "weekday_weekend": [
            {"label": "Weekday", "revenue": round(weekday_revenue, 2)},
            {"label": "Weekend", "revenue": round(weekend_revenue, 2)},
        ],
        "filters": {
            "categories": sorted(prepared["category"].fillna("Unknown").astype(str).unique().tolist()) if "category" in prepared else [],
            "payment_methods": sorted(prepared["payment_method"].fillna("Unknown").astype(str).unique().tolist()) if "payment_method" in prepared else [],
            "years_months": years_months,
        },
    }


def export_dashboard_data(df: pd.DataFrame, output_path: str | Path) -> Path:
    """Write the processed dashboard payload as UTF-8 JSON."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_dashboard_payload(df)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
