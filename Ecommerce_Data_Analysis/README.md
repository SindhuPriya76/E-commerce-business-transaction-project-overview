# E-Commerce Business Transaction Data Analysis

This project analyzes e-commerce transaction data using Python, Pandas, and web technologies to deliver business insights through an interactive dashboard.

## Milestone 1: Project Planning

The `business/` directory contains the project overview, requirements, problems, and analytical questions.

## Milestone 2: Business Requirements Document

`business/business_requirements.md` defines the BRD, including business objectives, business and functional requirements, non-functional requirements, the 19-field dataset contract, main business problems, analytical questions, scope, stakeholders, expected outcomes, and acceptance criteria.

## Milestone 3: Backend Data Preprocessing

The backend loads the supplied CSV without modifying the source file, inspects and validates it, removes only exact duplicate rows, normalizes categories, parses purchase dates, flags monetary and date inconsistencies, derives date fields, and exports the cleaned dataset.

Run:

```powershell
python Ecommerce_Data_Analysis\backend\main.py
```

Generated source-derived outputs:

- `dataset/cleaned_ecommerce_data.csv`
- `reports/data_inspection_report.md`
- `reports/data_cleaning_report.md`
- `reports/exploratory_analysis_report.md`

## Milestone 4: Data Analysis and Visualization

The dashboard payload and Chart.js views aggregate the cleaned dataset by month, year, category, payment method, discount tier, customer, order value, weekday/weekend status, and quarter.

The pipeline calculates total revenue, transactions, average order value, unique customers, discount amount, and average discount percentage.

The source dataset must be present before running the pipeline. No chart or KPI will be generated from fake records.

## Milestone 5: Frontend Dashboard

The dashboard uses the transaction-level payload exported by the Python pipeline. Category, payment method, year, and month selections update the six KPI cards and all Chart.js visualizations in the browser.

## Milestone 6: Data Connectivity and Integration

The integrated pipeline writes:

- `frontend/data/processed_ecommerce.csv`
- `frontend/data/dashboard-data.json`

The browser loads the JSON with `fetch()`, validates the required sections, updates filters and KPIs, and refreshes charts without cached fallback values.

## Milestone 7: Documentation

The `documentation/` folder contains project, business, dataset, preprocessing, function-level, connectivity, data-flow, architecture, and dashboard feature documentation.

## Milestone 8: Final Project Report

The complete report structure is in `report/final_project_report.md`. It contains no fabricated findings or dashboard screenshots. Source-derived sections remain pending until `dataset/ecommerce_transactions.csv` is supplied.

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
