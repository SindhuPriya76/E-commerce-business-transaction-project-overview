# Data Preprocessing Documentation

## Libraries

- Pandas: DataFrame loading, cleaning, grouping, and CSV export.
- NumPy: Numeric IQR calculations and array-based quantile operations.
- Python `json`: dashboard JSON serialization.
- Python `pathlib`: project-relative file paths.

## Inspection

`inspect_dataset()` reports dimensions, first and last records, names and types, missing values, exact duplicate count, descriptive statistics, and relationship/value checks.

## Cleaning decisions

| Operation | Treatment |
|---|---|
| Exact duplicates | Removed; count reported |
| Numeric values | Coerce malformed values to missing |
| Category labels | Trim; merge case/whitespace variants by first-seen spelling |
| Missing categories | Fill with `Unknown` and count |
| Purchase dates | Parse ISO and mixed day-first formats |
| `########` dates | Mark placeholder and parse as missing |
| Discount and price mismatches | Retain source values and add mismatch flags |
| Numeric outliers | Add IQR flags; do not delete |
| Missing numeric values | Preserve missing values; do not impute |

## Calculated fields

Purchase dates generate `order_year`, `order_month`, `order_month_name`, `order_year_month`, `order_quarter`, `order_day`, `order_weekday`, and `is_weekend`. Supplied values are compared with derived values and mismatches are audited.

## Outputs

- `dataset/cleaned_ecommerce_data.csv` for the milestone-specific cleaned export.
- `output/cleaned_dataset.csv` for the integrated pipeline.
- `frontend/data/processed_ecommerce.csv` for frontend integration.
- `reports/data_cleaning_report.md`
- `reports/exploratory_analysis_report.md`
