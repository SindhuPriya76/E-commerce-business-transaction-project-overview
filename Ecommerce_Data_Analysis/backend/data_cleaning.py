"""Data cleaning utilities with documented, auditable transformations."""

import re
from typing import Any

import numpy as np
import pandas as pd


NUMERIC_COLUMNS = [
    "price_inr",
    "discount_pct",
    "final_price_inr",
    "discount_amount_inr",
    "order_year",
    "order_month",
    "order_day",
]

CATEGORICAL_COLUMNS = [
    "category",
    "payment_method",
    "order_month_name",
    "order_year_month",
    "order_quarter",
    "order_weekday",
    "order_value_category",
    "discount_tier",
]


def clean_duplicate_rows(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Remove exact duplicate rows and report how many were removed."""
    duplicate_count = int(df.duplicated().sum())
    return df.drop_duplicates().copy(), duplicate_count


def coerce_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Convert recognized numeric fields; malformed values become missing and are flagged."""
    cleaned = df.copy()
    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    return cleaned


def clean_category_names(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Trim category names and merge case/whitespace variants using first-seen spelling."""
    cleaned = df.copy()
    audit: dict[str, Any] = {
        "trimmed_rows": 0,
        "case_variant_merges": 0,
        "variants": {},
    }
    if "category" not in cleaned.columns:
        return cleaned, audit

    original = cleaned["category"].astype("string")
    trimmed = original.str.strip()
    audit["trimmed_rows"] = int(
        ((original.notna()) & (trimmed != original)).sum()
    )

    canonical: dict[str, str] = {}
    case_changes: dict[str, list[str]] = {}
    mapped_values: list[str | pd.NA] = []
    for value in trimmed:
        if pd.isna(value):
            mapped_values.append(pd.NA)
            continue
        key = str(value).casefold()
        if key not in canonical:
            canonical[key] = str(value)
            case_changes.setdefault(str(value), []).append(str(value))
        else:
            mapped_values.append(canonical[key])
            if canonical[key] != str(value):
                audit["case_variant_merges"] += 1
                case_changes.setdefault(canonical[key], []).append(str(value))
            continue
        mapped_values.append(canonical[key])

    cleaned["category"] = pd.Series(mapped_values, index=cleaned.index, dtype="string")
    audit["variants"] = {
        canonical_value: sorted(set(variants))
        for canonical_value, variants in case_changes.items()
        if len(set(variants)) > 1
    }
    return cleaned, audit


def clean_categorical_missing_values(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Fill missing categorical labels with the documented 'Unknown' label."""
    cleaned = df.copy()
    missing_counts: dict[str, int] = {}
    for column in CATEGORICAL_COLUMNS:
        if column in cleaned.columns:
            count = int(cleaned[column].isna().sum())
            missing_counts[column] = count
            if count:
                cleaned[column] = cleaned[column].fillna("Unknown").astype("string")
    return cleaned, missing_counts


def parse_purchase_dates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Parse dates with an Indian/day-first policy and keep ambiguity auditable."""
    cleaned = df.copy()
    raw = cleaned["purchase_date"].astype("string") if "purchase_date" in cleaned else pd.Series(dtype="string")
    audit: dict[str, Any] = {
        "hash_or_placeholder_values": 0,
        "invalid_or_missing_values": 0,
        "day_first_values": 0,
        "month_first_values": 0,
        "ambiguous_day_month_values": 0,
    }
    if "purchase_date" not in cleaned.columns:
        return cleaned, audit

    normalized = raw.str.strip()
    placeholders = normalized.str.fullmatch(r"#+", na=False)
    audit["hash_or_placeholder_values"] = int(placeholders.sum())

    iso_format = normalized.str.fullmatch(r"\d{4}-\d{1,2}-\d{1,2}", na=False)
    parsed_iso = pd.to_datetime(
        normalized.where(iso_format),
        errors="coerce",
        format="%Y-%m-%d",
    )
    parsed_day_first = pd.to_datetime(
        normalized.mask(placeholders | iso_format),
        errors="coerce",
        dayfirst=True,
        format="mixed",
    )
    parsed_day_first = parsed_iso.fillna(parsed_day_first)

    for value in normalized.mask(placeholders).dropna():
        text = str(value)
        if re.search(r"[/-]", text):
            parts = re.split(r"[/-]", text)
            if len(parts) == 3:
                try:
                    first, second = int(parts[0]), int(parts[1])
                    if first <= 12 and second <= 12:
                        audit["ambiguous_day_month_values"] += 1
                    elif first <= 12:
                        audit["month_first_values"] += 1
                    elif second <= 12:
                        audit["day_first_values"] += 1
                except ValueError:
                    pass

    cleaned["purchase_date"] = parsed_day_first
    audit["invalid_or_missing_values"] = int(cleaned["purchase_date"].isna().sum())
    cleaned["purchase_date_parse_status"] = "valid"
    cleaned.loc[placeholders, "purchase_date_parse_status"] = "placeholder"
    cleaned.loc[
        cleaned["purchase_date"].isna() & ~placeholders,
        "purchase_date_parse_status",
    ] = "invalid_or_missing"
    return cleaned, audit


def validate_business_values(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Flag invalid business values and mismatches without modifying source values."""
    cleaned = df.copy()
    checks: dict[str, int] = {}

    for column in ("price_inr", "discount_amount_inr", "final_price_inr"):
        if column in cleaned.columns:
            numeric = pd.to_numeric(cleaned[column], errors="coerce")
            checks[f"{column}_negative"] = int((numeric < 0).sum())

    if "discount_pct" in cleaned.columns:
        discount = pd.to_numeric(cleaned["discount_pct"], errors="coerce")
        checks["discount_pct_out_of_range"] = int(
            ((discount < 0) | (discount > 100)).sum()
        )

    if {"price_inr", "discount_amount_inr", "final_price_inr"} <= set(cleaned.columns):
        price = pd.to_numeric(cleaned["price_inr"], errors="coerce")
        amount = pd.to_numeric(cleaned["discount_amount_inr"], errors="coerce")
        final = pd.to_numeric(cleaned["final_price_inr"], errors="coerce")
        mismatch = (
            (price.notna() & amount.notna() & final.notna())
            & ~((price - amount - final).abs().le(0.01))
        )
        checks["final_price_mismatch"] = int(mismatch.sum())
        cleaned["final_price_mismatch"] = mismatch
    else:
        cleaned["final_price_mismatch"] = False

    if {"price_inr", "discount_pct", "discount_amount_inr"} <= set(cleaned.columns):
        price = pd.to_numeric(cleaned["price_inr"], errors="coerce")
        discount = pd.to_numeric(cleaned["discount_pct"], errors="coerce")
        amount = pd.to_numeric(cleaned["discount_amount_inr"], errors="coerce")
        mismatch = (
            (price.notna() & discount.notna() & amount.notna())
            & ~((price * discount / 100 - amount).abs().le(0.01))
        )
        checks["discount_amount_mismatch"] = int(mismatch.sum())
        cleaned["discount_amount_mismatch"] = mismatch
    else:
        cleaned["discount_amount_mismatch"] = False

    return cleaned, checks


def validate_calculated_date_columns(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Derive date fields from purchase_date and document any existing mismatches."""
    cleaned = df.copy()
    mismatch_counts: dict[str, int] = {}
    if "purchase_date" not in cleaned.columns:
        return cleaned, mismatch_counts

    dates = pd.to_datetime(cleaned["purchase_date"], errors="coerce")

    derived = {
        "order_year": dates.dt.year,
        "order_month": dates.dt.month,
        "order_month_name": dates.dt.month_name(),
        "order_year_month": dates.dt.strftime("%Y-%m"),
        "order_quarter": "Q" + dates.dt.quarter.astype("Int64").astype("string"),
        "order_day": dates.dt.day,
        "order_weekday": dates.dt.day_name(),
        "is_weekend": dates.dt.day_of_week >= 5,
    }

    for column, values in derived.items():
        if column not in cleaned.columns:
            cleaned[column] = values
            mismatch_counts[f"{column}_missing_in_source"] = int(values.notna().sum())
            continue

        if pd.api.types.is_bool_dtype(cleaned[column]):
            supplied = cleaned[column].astype("string").str.lower().map(
                {"true": True, "false": False, "1": True, "0": False}
            )
        elif pd.api.types.is_numeric_dtype(cleaned[column]):
            supplied = pd.to_numeric(cleaned[column], errors="coerce")
        else:
            supplied = cleaned[column].astype("string").str.strip().str.casefold()
        derived_for_comparison = values
        if column not in ("order_quarter", "order_month_name", "order_weekday", "is_weekend"):
            derived_for_comparison = pd.to_numeric(values, errors="coerce")
            supplied_for_comparison = supplied
        elif pd.api.types.is_bool_dtype(values):
            supplied_for_comparison = supplied
            derived_for_comparison = values.astype("boolean")
        else:
            supplied_for_comparison = supplied
            derived_for_comparison = values.astype("string").str.strip().str.casefold()

        mismatch = (
            dates.notna()
            & supplied_for_comparison.notna()
            & ~supplied_for_comparison.eq(derived_for_comparison)
        )
        mismatch_counts[f"{column}_mismatch"] = int(mismatch.sum())

        if column == "is_weekend":
            cleaned[column] = values
        elif column in ("order_year", "order_month", "order_day"):
            cleaned[column] = values
        else:
            cleaned[column] = derived_for_comparison.astype("string")

    return cleaned, mismatch_counts


def flag_numeric_outliers(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Flag IQR outliers in monetary and discount fields without deleting or changing them."""
    cleaned = df.copy()
    audit: dict[str, Any] = {}
    outlier_columns = [
        column
        for column in ("price_inr", "discount_pct", "final_price_inr", "discount_amount_inr")
        if column in cleaned.columns
    ]
    for column in outlier_columns:
        numeric = pd.to_numeric(cleaned[column], errors="coerce")
        valid = numeric.dropna().to_numpy(dtype=float)
        if len(valid):
            q1 = float(np.quantile(valid, 0.25))
            q3 = float(np.quantile(valid, 0.75))
        else:
            q1 = np.nan
            q3 = np.nan
        iqr = q3 - q1 if np.isfinite(q1) and np.isfinite(q3) else np.nan
        lower = q1 - 1.5 * iqr if np.isfinite(iqr) else np.nan
        upper = q3 + 1.5 * iqr if np.isfinite(iqr) else np.nan
        flag = numeric.notna() & ((numeric < lower) | (numeric > upper))
        cleaned[f"{column}_outlier"] = flag
        audit[column] = {
            "count": int(flag.sum()),
            "lower_bound": None if pd.isna(lower) else float(lower),
            "upper_bound": None if pd.isna(upper) else float(upper),
        }
    return cleaned, audit


def clean_ecommerce_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Run all cleaning and preprocessing checks and return a clean DataFrame plus audit."""
    audit: dict[str, Any] = {}

    cleaned, duplicate_count = clean_duplicate_rows(df)
    audit["duplicates_removed"] = duplicate_count
    audit["missing_numeric_before_cleaning"] = {
        column: int(df[column].isna().sum())
        for column in NUMERIC_COLUMNS
        if column in df.columns
    }
    cleaned = coerce_numeric_columns(cleaned)
    cleaned, category_audit = clean_category_names(cleaned)
    audit["category_cleaning"] = category_audit
    cleaned, normalized_duplicate_count = clean_duplicate_rows(cleaned)
    audit["duplicates_removed"] += normalized_duplicate_count
    cleaned, missing_categorical = clean_categorical_missing_values(cleaned)
    audit["missing_categorical_filled_unknown"] = missing_categorical
    cleaned, date_audit = parse_purchase_dates(cleaned)
    audit["date_parsing"] = date_audit
    cleaned, business_checks = validate_business_values(cleaned)
    audit["business_validation"] = business_checks
    cleaned, date_column_mismatches = validate_calculated_date_columns(cleaned)
    audit["calculated_date_validation"] = date_column_mismatches
    cleaned, outlier_audit = flag_numeric_outliers(cleaned)
    audit["outliers"] = outlier_audit

    return cleaned, audit

