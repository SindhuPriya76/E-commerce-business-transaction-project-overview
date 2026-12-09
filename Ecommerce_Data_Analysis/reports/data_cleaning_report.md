# Data Cleaning and Preprocessing Report

The cleaning pipeline is implemented, but the supplied source CSV was not present in the workspace when this milestone was completed.

Place the source dataset at `dataset/ecommerce_transactions.csv`, then run:

```powershell
venv\Scripts\python.exe Ecommerce_Data_Analysis\backend\main.py
```

This generates `dataset/cleaned_ecommerce_data.csv` and replaces this report with the source-derived cleaning audit.

## Planned Cleaning Audit

- Duplicate-row removals
- Missing numeric values retained as missing
- Missing categorical values filled with `Unknown`
- Category normalization
- Purchase-date parsing and placeholder counts
- Negative, out-of-range, and mismatch findings
- Calculated date-column mismatches
- IQR outlier flags
