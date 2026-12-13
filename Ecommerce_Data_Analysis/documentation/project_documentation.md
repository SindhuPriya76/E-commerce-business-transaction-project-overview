# Project Overview Documentation

## Project title

E-Commerce Business Transaction Data Analysis and Visualization Dashboard

## Purpose

This project loads actual e-commerce transaction records, validates and preprocesses them with Python and Pandas, calculates business KPIs, and presents an interactive dashboard through HTML, CSS, JavaScript, and Chart.js.

## Technology stack

| Layer | Technologies |
|---|---|
| Data processing | Python, Pandas, NumPy |
| Visualization payload | Python JSON export |
| Frontend | HTML, CSS, JavaScript, Chart.js |
| Development environment | Visual Studio Code |
| Reports | Markdown and PDF output locations |

## Folder structure

- `dataset/`: source and cleaned CSV files.
- `backend/`: loading, cleaning, preprocessing, KPI, EDA, and JSON modules.
- `frontend/`: HTML, CSS, JavaScript, and generated data files.
- `documentation/`: architecture and function-level documentation.
- `reports/`: generated inspection, cleaning, KPI, and analysis reports.
- `business/`: requirements and analytical planning documents.

## Data and analysis scope

The project analyzes transaction volume, revenue, categories, customers, payment methods, discounts, order values, quarters, weekdays, weekends, and date trends. All monetary values are in INR.

## Architecture

```mermaid
flowchart LR
    A["Source CSV<br/>dataset/ecommerce_transactions.csv"] --> B["Python Backend"]
    B --> C["Cleaned DataFrame"]
    C --> D["KPI and EDA Calculations"]
    C --> E["Cleaned CSV and Dashboard JSON"]
    E --> F["Browser Fetch API"]
    F --> G["HTML/CSS Dashboard"]
    G --> H["Chart.js Visualizations"]
```

## Execution

Place the supplied source CSV at `dataset/ecommerce_transactions.csv`, then run:

```powershell
python Ecommerce_Data_Analysis\backend\main.py
```

The pipeline does not create synthetic data. It emits an explicit error when the source file is missing.

## Current implementation status

The source dataset has not been supplied to the workspace. Therefore, source-derived cleaned CSV files, dashboard JSON, KPIs, charts, and business findings cannot be considered complete until the actual CSV is processed.
