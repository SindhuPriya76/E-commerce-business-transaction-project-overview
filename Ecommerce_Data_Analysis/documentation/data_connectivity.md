# Data Connectivity

## Source of truth

The source of truth is `dataset/ecommerce_transactions.csv`. The Python pipeline reads this file once, cleans and validates it, calculates KPIs, and exports the dashboard payload.

## Generated frontend files

- `frontend/data/processed_ecommerce.csv`: cleaned transaction rows.
- `frontend/data/dashboard-data.json`: KPI, filter, and transaction-level data consumed by the browser.

The frontend does not connect directly to the source CSV or calculate business metrics from unprocessed records.

## Integration flow

1. `main.py` loads `dataset/ecommerce_transactions.csv`.
2. `data_cleaning.py` produces the cleaned DataFrame.
3. `kpi_calculation.py` calculates Python-generated metrics.
4. `dashboard_data.py` creates the dashboard JSON.
5. `script.js` loads the JSON with `fetch()`, populates filters, updates KPI cards, and rebuilds Chart.js charts.
6. The Refresh Data button reruns `fetch()` with cache disabled.

## Error handling

- A missing source CSV produces an explicit backend error.
- A missing or unreadable dashboard JSON produces a visible frontend status message.
- Invalid JSON or an invalid dashboard payload is rejected rather than interpreted as successful data.
- No synthetic fallback KPI or chart values are used.
