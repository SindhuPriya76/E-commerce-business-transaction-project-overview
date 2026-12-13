"""Business KPI calculations for the e-commerce transaction project."""

from pathlib import Path
from typing import Any

import pandas as pd


def add_revenue_column(df: pd.DataFrame) -> pd.DataFrame:
    """Add a reconciled final-revenue column using validated source values."""
    result = df.copy()
    if "final_price_inr" in result.columns:
        result["revenue_inr"] = pd.to_numeric(
            result["final_price_inr"], errors="coerce"
        )
    elif {"price_inr", "discount_amount_inr"} <= set(result.columns):
        price = pd.to_numeric(result["price_inr"], errors="coerce")
        discount = pd.to_numeric(
            result["discount_amount_inr"], errors="coerce"
        )
        result["revenue_inr"] = price - discount
    else:
        raise ValueError(
            "A revenue source is required: final_price_inr or "
            "price_inr and discount_amount_inr"
        )
    return result


def total_transactions(df: pd.DataFrame) -> int:
    """Formula: number of rows/transaction records."""
    return int(len(df))


def total_revenue(df: pd.DataFrame) -> float:
    """Formula: sum of final_price_inr/revenue_inr."""
    source = df["revenue_inr"] if "revenue_inr" in df else df["final_price_inr"]
    return float(pd.to_numeric(source, errors="coerce").sum(min_count=1) or 0.0)


def average_order_value(df: pd.DataFrame) -> float:
    """Formula: total revenue / number of valid revenue transactions."""
    source = df["revenue_inr"] if "revenue_inr" in df else df["final_price_inr"]
    values = pd.to_numeric(source, errors="coerce").dropna()
    return float(values.mean()) if len(values) else 0.0


def total_discount_amount(df: pd.DataFrame) -> float:
    """Formula: sum(discount_amount_inr)."""
    if "discount_amount_inr" not in df:
        return 0.0
    return float(
        pd.to_numeric(df["discount_amount_inr"], errors="coerce").sum(min_count=1)
        or 0.0
    )


def average_discount_percentage(df: pd.DataFrame) -> float:
    """Formula: mean(discount_pct) across valid percentage values."""
    if "discount_pct" not in df:
        return 0.0
    values = pd.to_numeric(df["discount_pct"], errors="coerce").dropna()
    values = values[(values >= 0) & (values <= 100)]
    return float(values.mean()) if len(values) else 0.0


def total_unique_customers(df: pd.DataFrame) -> int:
    """Formula: count of distinct non-missing user_id values."""
    if "user_id" not in df:
        return 0
    return int(df["user_id"].nunique(dropna=True))


def total_unique_products(df: pd.DataFrame) -> int:
    """Formula: count of distinct non-missing product_id values."""
    if "product_id" not in df:
        return 0
    return int(df["product_id"].nunique(dropna=True))


def highest_revenue_category(df: pd.DataFrame) -> tuple[str | None, float]:
    """Formula: category with the greatest sum of revenue."""
    if "category" not in df:
        return None, 0.0
    revenue = df["revenue_inr"] if "revenue_inr" in df else df["final_price_inr"]
    values = pd.DataFrame(
        {
            "category": df["category"].fillna("Unknown"),
            "revenue": pd.to_numeric(revenue, errors="coerce").fillna(0),
        }
    )
    totals = values.groupby("category", sort=True)["revenue"].sum()
    if totals.empty:
        return None, 0.0
    name = str(totals.idxmax())
    return name, float(totals.max())


def most_used_payment_method(df: pd.DataFrame) -> tuple[str | None, int]:
    """Formula: payment method with the highest transaction count."""
    if "payment_method" not in df:
        return None, 0
    counts = df["payment_method"].fillna("Unknown").value_counts()
    if counts.empty:
        return None, 0
    name = str(counts.idxmax())
    return name, int(counts.max())


def monthly_revenue(df: pd.DataFrame) -> pd.Series:
    """Formula: sum(revenue) grouped by order_year_month."""
    if "purchase_date" not in df and "order_year_month" not in df:
        return pd.Series(dtype="float64")

    result = df.copy()
    if "order_year_month" not in result:
        dates = pd.to_datetime(result["purchase_date"], errors="coerce")
        result["order_year_month"] = dates.dt.strftime("%Y-%m")
    revenue = pd.to_numeric(
        result["revenue_inr"]
        if "revenue_inr" in result
        else result["final_price_inr"],
        errors="coerce",
    )
    result["revenue_inr"] = revenue
    return (
        result.dropna(subset=["order_year_month"])
        .groupby("order_year_month", sort=True)["revenue_inr"]
        .sum()
        .astype(float)
    )


def weekend_weekday_revenue(df: pd.DataFrame) -> tuple[float, float]:
    """Formula: sum(revenue) for weekend and weekday transaction groups."""
    revenue = pd.to_numeric(
        df["revenue_inr"]
        if "revenue_inr" in df
        else df["final_price_inr"],
        errors="coerce",
    )

    if "is_weekend" in df:
        weekend = df["is_weekend"].fillna(False).astype(bool)
    elif "purchase_date" in df:
        dates = pd.to_datetime(df["purchase_date"], errors="coerce")
        weekend = dates.dt.day_of_week >= 5
    else:
        return 0.0, 0.0

    return (
        float(revenue[weekend].sum(min_count=1) or 0.0),
        float(revenue[~weekend].sum(min_count=1) or 0.0),
    )


def revenue_by_column(df: pd.DataFrame, column: str) -> pd.Series:
    """Return final revenue grouped by a source or derived column."""
    if column not in df:
        return pd.Series(dtype="float64")
    prepared = df.copy()
    revenue = pd.to_numeric(
        prepared["revenue_inr"]
        if "revenue_inr" in prepared
        else prepared["final_price_inr"],
        errors="coerce",
    )
    prepared["revenue_inr"] = revenue
    return (
        prepared.dropna(subset=[column])
        .assign(group=prepared[column].fillna("Unknown").astype(str))
        .groupby("group", sort=True)["revenue_inr"]
        .sum()
        .astype(float)
    )


def year_revenue(df: pd.DataFrame) -> pd.Series:
    """Calculate revenue by order year."""
    if "order_year" in df:
        return revenue_by_column(df, "order_year")
    if "purchase_date" not in df:
        return pd.Series(dtype="float64")
    prepared = df.copy()
    prepared["order_year"] = pd.to_datetime(
        prepared["purchase_date"], errors="coerce"
    ).dt.year
    return revenue_by_column(prepared, "order_year")


def quarter_revenue(df: pd.DataFrame) -> pd.Series:
    """Calculate revenue by order quarter."""
    if "order_quarter" in df:
        return revenue_by_column(df, "order_quarter")
    if "purchase_date" not in df:
        return pd.Series(dtype="float64")
    prepared = df.copy()
    dates = pd.to_datetime(prepared["purchase_date"], errors="coerce")
    prepared["order_quarter"] = "Q" + dates.dt.quarter.astype("Int64").astype("string")
    return revenue_by_column(prepared, "order_quarter")


def weekday_revenue(df: pd.DataFrame) -> pd.Series:
    """Calculate revenue by weekday name."""
    if "order_weekday" in df:
        return revenue_by_column(df, "order_weekday")
    if "purchase_date" not in df:
        return pd.Series(dtype="float64")
    prepared = df.copy()
    prepared["order_weekday"] = pd.to_datetime(
        prepared["purchase_date"], errors="coerce"
    ).dt.day_name()
    return revenue_by_column(prepared, "order_weekday")


def calculate_all_kpis(df: pd.DataFrame) -> dict[str, Any]:
    """Calculate every Milestone 6 KPI and preserve reusable sub-results."""
    prepared = add_revenue_column(df)
    highest_category, category_revenue = highest_revenue_category(prepared)
    payment_method, payment_count = most_used_payment_method(prepared)
    weekend_revenue, weekday_total_revenue = weekend_weekday_revenue(prepared)

    return {
        "total_transactions": total_transactions(prepared),
        "total_revenue": total_revenue(prepared),
        "average_order_value": average_order_value(prepared),
        "total_discount_amount": total_discount_amount(prepared),
        "average_discount_percentage": average_discount_percentage(prepared),
        "total_unique_customers": total_unique_customers(prepared),
        "total_unique_products": total_unique_products(prepared),
        "highest_revenue_category": highest_category,
        "highest_revenue_category_value": category_revenue,
        "most_used_payment_method": payment_method,
        "most_used_payment_method_count": payment_count,
        "monthly_revenue": monthly_revenue(prepared),
        "year_revenue": year_revenue(prepared),
        "quarter_revenue": quarter_revenue(prepared),
        "weekday_revenue_by_day": weekday_revenue(prepared),
        "weekend_revenue": weekend_revenue,
        "weekday_revenue": weekday_total_revenue,
    }


def write_kpi_report(kpis: dict[str, Any], output_path: str | Path) -> Path:
    """Write KPI values and formulas as a Markdown report."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Milestone 6: Business KPI Report",
        "",
        "| KPI | Value | Formula |",
        "|---|---:|---|",
        f"| Total Transactions | {kpis['total_transactions']} | `COUNT(rows)` |",
        f"| Total Revenue (INR) | {kpis['total_revenue']:,.2f} | `SUM(final_price_inr)` |",
        f"| Average Order Value (INR) | {kpis['average_order_value']:,.2f} | `SUM(revenue) / COUNT(valid revenue values)` |",
        f"| Total Discount Amount (INR) | {kpis['total_discount_amount']:,.2f} | `SUM(discount_amount_inr)` |",
        f"| Average Discount Percentage | {kpis['average_discount_percentage']:,.2f}% | `MEAN(discount_pct)` for values between 0 and 100 |",
        f"| Total Unique Customers | {kpis['total_unique_customers']} | `COUNT DISTINCT(user_id)` |",
        f"| Total Unique Products | {kpis['total_unique_products']} | `COUNT DISTINCT(product_id)` |",
        f"| Highest Revenue Category | {kpis['highest_revenue_category']} | `MAX(SUM(revenue) GROUP BY category)` |",
        f"| Highest Revenue Category Value (INR) | {kpis['highest_revenue_category_value']:,.2f} | Revenue sum for the highest category |",
        f"| Most Used Payment Method | {kpis['most_used_payment_method']} | `MODE(payment_method)` |",
        f"| Most Used Payment Method Transactions | {kpis['most_used_payment_method_count']} | `MAX(COUNT(payment_method) GROUP BY payment_method)` |",
        f"| Weekend Revenue (INR) | {kpis['weekend_revenue']:,.2f} | `SUM(revenue WHERE is_weekend)` |",
        f"| Weekday Revenue (INR) | {kpis['weekday_revenue']:,.2f} | `SUM(revenue WHERE NOT is_weekend)` |",
        "",
        "## Monthly Revenue",
        "",
        "| Month | Revenue (INR) |",
        "|---|---:|",
    ]

    monthly = kpis["monthly_revenue"]
    if monthly.empty:
        lines.append("| No valid monthly data | 0.00 |")
    else:
        for month, revenue in monthly.items():
            lines.append(f"| {month} | {revenue:,.2f} |")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path
