"""Entry point for the e-commerce transaction analysis pipeline."""

from data_loading import (
    DEFAULT_DATASET_PATH,
    display_inspection,
    inspect_dataset,
    load_dataset,
    write_inspection_report,
)
from pathlib import Path
from data_cleaning import clean_ecommerce_data
from data_preprocessing import save_cleaned_dataset, write_cleaning_report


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
    dataset_path = project_root / "dataset" / "cleaned_ecommerce_data.csv"
    report_path = project_root / "reports" / "data_cleaning_report.md"

    saved_path = save_cleaned_dataset(cleaned, dataset_path)
    written_report = write_cleaning_report(
        audit,
        original_rows,
        len(cleaned),
        report_path,
    )

    print(f"Original rows: {original_rows}")
    print(f"Exact duplicate rows removed: {audit['duplicates_removed']}")
    print(f"Cleaned rows retained: {len(cleaned)}")
    print(f"Cleaned dataset written to: {saved_path}")
    print(f"Cleaning report written to: {written_report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_milestone_3())
