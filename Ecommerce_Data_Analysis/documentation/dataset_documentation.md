# Dataset Documentation

## Source

The source file is `dataset/ecommerce_transactions.csv`. The workspace did not contain this file when the implementation was documented, so no source-derived statistics can be reported yet.

## 19-column schema

| Field | Purpose | Expected treatment |
|---|---|---|
| `user_id` | Customer identifier | Count unique values; missing values remain missing |
| `product_id` | Product identifier | Count unique values; missing values remain missing |
| `category` | Product category | Trim and merge case/whitespace variants |
| `price_inr` | Original price | Numeric and non-negative validation |
| `discount_pct` | Discount percentage | Numeric validation from 0 to 100 |
| `final_price_inr` | Final transaction price | Numeric validation and reconciliation |
| `payment_method` | Payment channel | Categorical normalization |
| `purchase_date` | Purchase date | ISO or day-first parsing with placeholder detection |
| `discount_amount_inr` | Discount value | Numeric validation and price-percentage reconciliation |
| `order_year` | Derived year | Re-derived from purchase date |
| `order_month` | Derived numeric month | Re-derived from purchase date |
| `order_month_name` | Derived month name | Re-derived from purchase date |
| `order_year_month` | Derived year-month period | Re-derived from purchase date |
| `order_quarter` | Derived quarter | Re-derived from purchase date |
| `order_day` | Derived day | Re-derived from purchase date |
| `order_weekday` | Derived weekday | Re-derived from purchase date |
| `is_weekend` | Weekend indicator | Re-derived from purchase date |
| `order_value_category` | Order-value segment | Preserved or validated as source-derived category |
| `discount_tier` | Discount segment | Preserved or derived only from documented rules |

## Data-quality rules

- Exact duplicate rows may be removed.
- Valid records are not removed merely because a price is unusual.
- Numeric values that cannot be parsed become missing and are not invented.
- Negative values and mismatches are retained with audit flags.
- Hash-only date previews are recorded as placeholders and parsed as missing.
- IQR outliers are flagged, not deleted.
