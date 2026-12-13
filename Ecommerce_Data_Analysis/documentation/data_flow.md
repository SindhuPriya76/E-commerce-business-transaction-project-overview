# Data Flow Documentation

## System data flow

```mermaid
flowchart TD
    S["Supplied source CSV"] --> L["Load: data_loading.load_dataset"]
    L --> I["Inspect shape, types, missing values, duplicates"]
    I --> C["Clean: data_cleaning.clean_ecommerce_data"]
    C --> P["Export cleaned CSV"]
    C --> K["Calculate KPIs"]
    C --> E["Generate EDA summaries"]
    K --> J["Build dashboard JSON"]
    E --> R["Write Markdown reports"]
    P --> O["frontend/data/processed_ecommerce.csv"]
    J --> F["frontend/data/dashboard-data.json"]
    F --> W["JavaScript fetch"]
    W --> D["KPI cards and Chart.js charts"]
```

## Processing steps

1. Load `dataset/ecommerce_transactions.csv`.
2. Inspect dimensions, names, types, missing values, duplicates, and relationships.
3. Remove exact duplicate rows.
4. Coerce recognized numeric fields.
5. Trim and canonicalize category labels.
6. Replace missing categorical labels with `Unknown` with an auditable count.
7. Parse purchase dates and mark placeholders or invalid values.
8. Derive date fields and report source mismatches.
9. Flag negative values, invalid percentages, mismatches, and IQR outliers.
10. Export cleaned transaction data.
11. Calculate KPIs and dashboard aggregates.
12. Export JSON to `frontend/data/`.
13. Fetch JSON in the browser and apply filters.
