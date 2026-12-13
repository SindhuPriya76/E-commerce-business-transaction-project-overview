"""Entry point for the e-commerce transaction analysis pipeline."""

from data_loading import (
    DEFAULT_DATASET_PATH,
    display_inspection,
    inspect_dataset,
    load_dataset,
    write_inspection_report,
)
from pathlib import Path
from shutil import copy2
from data_cleaning import clean_ecommerce_data
from data_preprocessing import save_cleaned_dataset, write_cleaning_report
from kpi_calculation import calculate_all_kpis, write_kpi_report
from dashboard_data import export_dashboard_data
from exploratory_analysis import calculate_eda_payload, write_eda_report


def run_milestone_2() -> int:
    """Load and inspect the supplied transaction CSV."""
    try:
        df = load_dataset(DEFAULT_DATASET_PATH)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    report = inspect_dataset(df)
    display_inspection(report)

    output_path = Path(__file__).resolve().parent.parent / "reports" / "data_inspection_report.md"
    written_path = write_inspection_report(df, report, output_path)
    print(f"\nInspection report written to: {written_path}")
    return 0


def run_milestone_3() -> int:
    """Clean, validate, preprocess, and save the supplied transaction CSV."""
    try:
        df = load_dataset(DEFAULT_DATASET_PATH)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    original_rows = len(df)
    cleaned, audit = clean_ecommerce_data(df)

    project_root = Path(__file__).resolve().parent.parent
    original_copy = project_root / "dataset" / "original_dataset.csv"
    copy2(DEFAULT_DATASET_PATH, original_copy)
    dataset_path = project_root / "dataset" / "cleaned_ecommerce_data.csv"
    report_path = project_root / "reports" / "data_cleaning_report.md"

    saved_path = save_cleaned_dataset(cleaned, dataset_path)
    written_report = write_cleaning_report(
        audit,
        original_rows,
        len(cleaned),
        report_path,
    )
    eda_report_path = (
        project_root / "reports" / "exploratory_analysis_report.md"
    )
    eda_payload = calculate_eda_payload(cleaned)
    written_eda_report = write_eda_report(
        eda_payload,
        eda_report_path,
    )

    print(f"Original rows: {original_rows}")
    print(f"Exact duplicate rows removed: {audit['duplicates_removed']}")
    print(f"Cleaned rows retained: {len(cleaned)}")
    print(f"Cleaned dataset written to: {saved_path}")
    print(f"Cleaning report written to: {written_report}")
    print(f"EDA report written to: {written_eda_report}")
    return 0


def run_milestone_6() -> int:
    """Calculate and report business KPIs using the cleaned dataset."""
    try:
        df = load_dataset(DEFAULT_DATASET_PATH)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    cleaned, _ = clean_ecommerce_data(df)
    kpis = calculate_all_kpis(cleaned)

    project_root = Path(__file__).resolve().parent.parent
    report_path = project_root / "reports" / "kpi_report.md"
    written_report = write_kpi_report(kpis, report_path)

    print(f"Total Transactions: {kpis['total_transactions']}")
    print(f"Total Revenue: INR {kpis['total_revenue']:,.2f}")
    print(f"Average Order Value: INR {kpis['average_order_value']:,.2f}")
    print(f"Total Discount Amount: INR {kpis['total_discount_amount']:,.2f}")
    print(f"Average Discount Percentage: {kpis['average_discount_percentage']:,.2f}%")
    print(f"Total Unique Customers: {kpis['total_unique_customers']}")
    print(f"Total Unique Products: {kpis['total_unique_products']}")
    print(
        f"Highest Revenue Category: {kpis['highest_revenue_category']} "
        f"(INR {kpis['highest_revenue_category_value']:,.2f})"
    )
    print(
        f"Most Used Payment Method: {kpis['most_used_payment_method']} "
        f"({kpis['most_used_payment_method_count']} transactions)"
    )
    print(f"Weekend Revenue: INR {kpis['weekend_revenue']:,.2f}")
    print(f"Weekday Revenue: INR {kpis['weekday_revenue']:,.2f}")
    print(f"KPI report written to: {written_report}")
    return 0


def run_integrated_pipeline() -> int:
    """Run cleaning, KPI, JSON export, and report generation."""
    try:
        df = load_dataset(DEFAULT_DATASET_PATH)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    cleaned, audit = clean_ecommerce_data(df)
    project_root = Path(__file__).resolve().parent.parent
    original_copy = project_root / "dataset" / "original_dataset.csv"
    copy2(DEFAULT_DATASET_PATH, original_copy)

    cleaned_path = save_cleaned_dataset(
        cleaned,
        project_root / "output" / "cleaned_dataset.csv",
    )
    frontend_cleaned_path = save_cleaned_dataset(
        cleaned,
        project_root / "frontend" / "data" / "processed_ecommerce.csv",
    )
    required_cleaned_path = save_cleaned_dataset(
        cleaned,
        project_root / "frontend" / "data" / "cleaned_data.csv",
    )
    report_path = write_cleaning_report(
        audit,
        len(df),
        len(cleaned),
        project_root / "reports" / "data_cleaning_report.md",
    )
    kpis = calculate_all_kpis(cleaned)
    kpi_path = write_kpi_report(kpis, project_root / "reports" / "kpi_report.md")
    json_path = export_dashboard_data(
        cleaned,
        project_root / "frontend" / "data" / "dashboard-data.json",
    )

    print(f"Cleaned dataset: {cleaned_path}")
    print(f"Frontend processed CSV: {frontend_cleaned_path}")
    print(f"Cleaning report: {report_path}")
    print(f"KPI report: {kpi_path}")
    print(f"Dashboard JSON: {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_integrated_pipeline())
