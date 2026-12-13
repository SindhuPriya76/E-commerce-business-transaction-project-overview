# Dashboard Features Documentation

## Layout

The dashboard uses a dark navy left sidebar, a white main canvas, rounded KPI cards, responsive chart cards, and blue/purple Chart.js visualizations.

## Navigation

- Overview
- Monthly Sales
- Yearly Sales
- Quarterly Sales
- Categories
- Payments
- Discounts
- Customers
- Orders
- Day Type

## KPI cards

- Total Revenue
- Total Transactions
- Average Order Value
- Unique Customers
- Total Discount
- Average Discount Percentage

## Filters

Category, payment method, year, and month selections recompute the KPI cards and chart data from the transaction rows in the loaded dashboard JSON.

## Charts

| Chart | Type | Source |
|---|---|---|
| Monthly Revenue | Bar | Filtered `order_year_month` and `revenue_inr` |
| Year-wise Revenue | Bar | Filtered `order_year` and `revenue_inr` |
| Quarterly Revenue | Bar | Filtered `order_quarter` and `revenue_inr` |
| Category Sales | Horizontal bar | Filtered `category` and `revenue_inr` |
| Payment Methods | Doughnut | Filtered `payment_method` transaction counts |
| Discount Tiers | Bar | Filtered discount tier or derived discount band |
| Customer Purchases | Bar | Filtered `user_id` transaction counts |
| Weekday vs Weekend | Bar | Filtered `is_weekend` and `revenue_inr` |
| Order Value Category | Pie | Filtered `order_value_category` transaction counts |

## Refresh behavior

The Refresh Data button calls `loadDashboard()`, disables browser caching, appends a cache-busting parameter, validates the JSON structure, and recreates chart instances.

## Error behavior

When no valid dashboard JSON is available, the status message identifies the missing integration outputs and KPI cards display `-`. The dashboard does not replace missing data with hardcoded values.
