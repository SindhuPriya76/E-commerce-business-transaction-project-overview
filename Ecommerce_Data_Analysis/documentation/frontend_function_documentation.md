# Frontend Function-Level Documentation

## Files

- `frontend/index.html`: dashboard structure and chart canvas elements.
- `frontend/style.css`: responsive professional dashboard styling.
- `frontend/script.js`: data loading, filter behavior, KPI updates, and Chart.js rendering.

## JavaScript functions

| Function | Input | Output / behavior |
|---|---|---|
| `formatInr` | Numeric value | INR-formatted display string |
| `chartOptions` | Optional Chart.js overrides | Revenue-chart configuration |
| `countChartOptions` | Optional Chart.js overrides | Count-chart configuration |
| `circularChartOptions` | None | Doughnut/pie chart configuration |
| `destroyAndCreate` | Canvas ID and chart configuration | Recreates the chart after data changes |
| `setKpis` | KPI dictionary or `null` | Updates six KPI card elements |
| `populateFilters` | Filter dictionary | Populates category, payment, year, and month selections |
| `updateMonthOptions` | Current year selection | Rebuilds month options |
| `sumBy` | Rows and field | Label/revenue pairs |
| `countBy` | Rows and field | Label/count pairs |
| `discountTier` | Transaction row | Supplied tier or derived discount band |
| `applyFilters` | DOM filter selections | Updates KPI cards and all chart datasets |
| `loadDashboard` | None | Fetches, validates, and applies `dashboard-data.json` |

## Communication

`loadDashboard()` sends an HTTP `fetch()` request to `frontend/data/dashboard-data.json`. The refresh button calls the same function with a cache-busting query parameter. The JSON must contain `transactions`, `kpis`, and `filters`; otherwise it is rejected.
