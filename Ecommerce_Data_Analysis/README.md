# E-Commerce Business Transaction Data Analysis

This project analyzes e-commerce transaction data using Python, Pandas, and web technologies to deliver business insights through an interactive dashboard.

## Milestone 1: Business Requirements

The `business/` directory contains the initial business overview, requirements, problems, and questions.

## Planned Structure

- `business/`: business requirements and problem framing
- `backend/`: loading, cleaning, preprocessing, analysis, visualization, and orchestration
- `frontend/`: interactive HTML, CSS, and JavaScript dashboard
- `documentation/`: technical documentation and data-flow references
- `reports/`: analysis findings and generated reports
- `dataset/`: source CSV dataset

## Dataset

Place the supplied source file at:

`dataset/ecommerce_transactions.csv`

The file was not present in the workspace at implementation time, so no sample or synthetic dataset was created. The business documentation is written against the supplied reference schema and does not assume that sample rows represent the complete data.

## Milestone 2: Data Loading and Inspection

Place the supplied CSV at `dataset/ecommerce_transactions.csv`, then run:

```powershell
venv\Scripts\python.exe Ecommerce_Data_Analysis\backend\main.py
```

The inspection prints dimensions, column types, missing values, duplicate rows, incorrect-value checks, first and last records, and descriptive statistics. It also writes `reports/data_inspection_report.md`.

## Milestone 3: Data Cleaning and Preprocessing

The pipeline applies documented cleaning rules, including exact duplicate removal, category normalization, date parsing, numeric conversion, and business-value validation.

Run it with:

```powershell
venv\Scripts\python.exe Ecommerce_Data_Analysis\backend\main.py
```

Outputs:

- `dataset/cleaned_ecommerce_data.csv`
- `reports/data_cleaning_report.md`

The cleaning process does not delete outliers or repair mismatched prices, discounts, or final prices. It adds outlier flags and mismatch flags so source values remain traceable.

## Milestone 6: KPI Calculation

Run:

```powershell
venv\Scripts\python.exe Ecommerce_Data_Analysis\backend\main.py
```

The pipeline calculates transaction count, final revenue, average order value, discount totals and average, unique customers/products, top category, top payment method, monthly revenue, weekday revenue, and weekend revenue.

The KPI report is written to:

- `reports/kpi_report.md`
