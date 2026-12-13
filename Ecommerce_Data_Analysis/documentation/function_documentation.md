# Backend Function-Level Documentation

## data_loading.py

| Function | Description | Input | Output |
|---|---|---|---|
| `load_dataset` | Loads the supplied CSV. | Dataset path | Pandas DataFrame or documented file/value error |
| `check_incorrect_values` | Checks ranges, dates, identifiers, and price relationships. | DataFrame | Issue dictionary |
| `inspect_dataset` | Collects shape, types, missing values, duplicates, statistics, and validation issues. | DataFrame | Inspection dictionary |
| `display_inspection` | Prints inspection results. | Inspection dictionary | Console output |
| `write_inspection_report` | Creates the Markdown inspection report. | DataFrame, report, path | Written path |

## data_cleaning.py

| Function | Description | Input | Output |
|---|---|---|---|
| `clean_duplicate_rows` | Removes exact duplicate rows. | DataFrame | Cleaned DataFrame and duplicate count |
| `coerce_numeric_columns` | Converts recognized numeric fields. | DataFrame | DataFrame with numeric coercion |
| `clean_category_names` | Trims and canonicalizes category values. | DataFrame | DataFrame and cleaning audit |
| `clean_categorical_missing_values` | Records and labels missing categorical values as `Unknown`. | DataFrame | DataFrame and missing-count map |
| `parse_purchase_dates` | Parses dates using ISO and day-first mixed formats. | DataFrame | DataFrame and date audit |
| `validate_business_values` | Flags negative, out-of-range, and inconsistent values. | DataFrame | Flagged DataFrame and counts |
| `validate_calculated_date_columns` | Derives date fields and reports source mismatches. | DataFrame | DataFrame and mismatch counts |
| `flag_numeric_outliers` | Adds IQR-based outlier flags without deleting values. | DataFrame | DataFrame and bounds audit |
| `clean_ecommerce_data` | Runs the complete cleaning pipeline. | DataFrame | Cleaned DataFrame and complete audit |

## data_preprocessing.py

| Function | Description | Input | Output |
|---|---|---|---|
| `save_cleaned_dataset` | Exports a DataFrame to CSV. | DataFrame, output path | Written path |
| `write_cleaning_report` | Writes the cleaning audit. | Audit, row counts, path | Written path |

## exploratory_analysis.py

| Function | Description | Input | Output |
|---|---|---|---|
| `generate_descriptive_statistics` | Produces descriptive statistics. | DataFrame | Pandas DataFrame |
| `calculate_missing_summary` | Calculates missing counts and percentages. | DataFrame | Pandas DataFrame |
| `calculate_category_summary` | Groups category count and revenue. | DataFrame | Pandas DataFrame |
| `calculate_payment_summary` | Groups payment-method count and revenue. | DataFrame | Pandas DataFrame |
| `calculate_eda_payload` | Collects shape, types, missing values, statistics, and summaries. | DataFrame | EDA dictionary |
| `write_eda_report` | Writes the EDA report. | EDA dictionary, path | Written path |

## kpi_calculation.py

Key functions include `add_revenue_column`, `total_transactions`, `total_revenue`, `average_order_value`, `total_discount_amount`, `average_discount_percentage`, `total_unique_customers`, `total_unique_products`, `highest_revenue_category`, `most_used_payment_method`, `monthly_revenue`, `year_revenue`, `quarter_revenue`, `weekday_revenue`, `weekend_weekday_revenue`, `calculate_all_kpis`, and `write_kpi_report`.

Each KPI function accepts a transaction DataFrame and returns a scalar, Series, tuple, or KPI dictionary. `calculate_all_kpis` is the main aggregation entry point.

## dashboard_data.py

| Function | Description | Input | Output |
|---|---|---|---|
| `_sum_by` | Sums final revenue by a field. | DataFrame and field | Label/revenue list |
| `_count_by` | Counts transactions by a field. | DataFrame and field | Label/count list |
| `_binned_count` | Bins numeric values and counts records. | Series, bins, labels | Label/count list |
| `build_dashboard_payload` | Builds KPIs, filters, aggregates, and transaction rows. | Cleaned DataFrame | Dashboard dictionary |
| `export_dashboard_data` | Writes dashboard JSON. | DataFrame and path | Written path |

## main.py

| Function | Description | Input | Output |
|---|---|---|---|
| `run_milestone_2` | Loads and inspects the source. | None | Exit code |
| `run_milestone_3` | Cleans data and writes cleaning outputs. | None | Exit code |
| `run_milestone_6` | Calculates and writes KPIs. | None | Exit code |
| `run_integrated_pipeline` | Runs cleaning, KPI, reports, CSV, and JSON generation. | None | Exit code |
