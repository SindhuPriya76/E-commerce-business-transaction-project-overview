# Business Requirements

## 1. Project Objective

Develop a complete, reproducible e-commerce transaction analysis that uses Pandas and web technologies to identify sales patterns, customer purchasing behavior, category performance, payment preferences, seasonal demand, and discount effectiveness.

All reported monetary values must use Indian Rupees (INR).

## 2. Dataset Overview

The supplied dataset is the source of reference and must contain or map to the following fields:

| Field | Description |
|---|---|
| user_id | Identifier for the purchasing customer |
| product_id | Identifier for the purchased product |
| category | Product category |
| price_inr | Original product price |
| discount_pct | Discount percentage applied |
| final_price_inr | Customer-facing transaction price after discount |
| payment_method | Payment type used for the purchase |
| purchase_date | Date on which the purchase occurred |
| discount_amount_inr | Monetary discount amount |
| order_year | Year derived from purchase date |
| order_month | Numeric month derived from purchase date |
| order_month_name | Month name derived from purchase date |
| order_year_month | Combined year and month period |
| order_quarter | Calendar quarter of the purchase |
| order_day | Day of month of the purchase |
| order_weekday | Name or identifier of the weekday |
| is_weekend | Whether the purchase occurred on a weekend |
| order_value_category | Transaction value classification |
| discount_tier | Discount percentage classification |

The schema is a requirement, but sample rows must not be treated as evidence of the complete dataset.

## 3. Business Objectives

1. Measure transaction volume and revenue.
2. Identify top-performing and underperforming categories and products.
3. Analyze purchasing behavior across customers and time periods.
4. Understand the relationship between discounts and sales.
5. Compare preferred payment methods and order values.
6. Identify seasonal, weekday, weekend, monthly, quarterly, and annual patterns.
7. Produce decision-ready reports and interactive dashboard views.

## 4. Functional Requirements

- Load the dataset from `dataset/ecommerce_transactions.csv`.
- Validate required columns, data types, unique identifiers, and value ranges.
- Standardize purchase dates and derived date fields.
- Report missing values, duplicate records, and invalid monetary or percentage values.
- Perform exploratory and business-level analysis using Pandas.
- Create reusable backend functions for loading, cleaning, preprocessing, analysis, and visualization.
- Provide interactive dashboard filtering for date, category, payment method, discount tier, and order value category where the dataset supports it.
- Generate tabular, chart, and summary outputs that can be traced to source data.
- Document assumptions and clearly distinguish supplied values from derived metrics.

## 5. Analytical Requirements

The system should calculate or present:

- Transaction count, gross value, final revenue, and discount value.
- Average original price, average final price, and average discount.
- Revenue and transaction counts by category, product, payment method, discount tier, year, month, quarter, weekday, and weekend status.
- Unique customer and repeat-customer counts where repeat behavior can be inferred from `user_id`.
- Top and bottom performers using clear ranking methods.
- Discount uplift or discount-correlated patterns without asserting causation.
- Data quality and distribution summaries.

## 6. Scope

### Included

- Descriptive transaction analysis.
- Customer and product-level aggregation.
- Time-series and categorical breakdowns.
- Discount, payment, and order-value analysis.
- Static reports and an interactive frontend.

### Excluded Unless Added Later

- Real-time payment or transaction integration.
- Personal customer identity enrichment.
- Predictive demand or revenue forecasting.
- Causal discount experimentation.
- Inventory and logistics optimization.
- Fraud detection and authentication.

## 7. Key Stakeholders

- Executive leadership
- Sales and category management
- Marketing and promotions
- Finance
- Customer analytics
- Operations

## 8. Expected Business Outcomes

- A cleaner, validated transaction dataset.
- A repeatable analysis pipeline.
- Identification of major sales and discount drivers.
- Evidence-based promotion and merchandising recommendations.
- An interactive dashboard for exploring business performance.
- Clear limitations and assumptions for all findings.
