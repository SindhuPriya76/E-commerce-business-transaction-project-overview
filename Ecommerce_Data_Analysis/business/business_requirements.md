# Business Requirements Document (BRD)

**Project:** E-Commerce Business Transaction Data Analysis and Visualization Dashboard

**Milestone:** 2 - Business Requirements Documentation

**Currency:** Indian Rupees (INR)

**Status:** Requirements are defined; actual business findings depend on the supplied transaction dataset.

## 1. Business Overview

The project converts transaction-level e-commerce data into validated sales, customer, category, payment, discount, and time-period insights. Python and Pandas will be used to load, clean, analyze, and export the data. HTML, CSS, JavaScript, and Chart.js will present the results in an interactive dashboard.

The intended users are executives and operating teams who need to understand revenue drivers, purchasing behaviour, transaction timing, promotions, and payment preferences. The analysis is descriptive and diagnostic; it does not demonstrate causation or predict future results unless an additional analytical phase is added.

## 2. Business Objectives

1. Measure transaction volume, gross value, discount value, and final revenue.
2. Identify high-performing and low-performing product categories.
3. Understand monthly, quarterly, weekday, and weekend purchase patterns.
4. Analyze customer purchasing frequency and transaction behaviour.
5. Compare payment methods by transaction volume and revenue.
6. Evaluate whether discount levels are associated with changes in sales value or transaction volume.
7. Identify low, medium, and high-value transaction distributions.
8. Provide an interactive dashboard and traceable analytical reports for business decisions.

## 3. Business Requirements

| ID | Requirement |
|---|---|
| BR-01 | Use the supplied CSV as the source of truth; do not create synthetic transaction records or present assumptions as business evidence. |
| BR-02 | Report gross value, final revenue, discount amount, and average order value in INR. |
| BR-03 | Compare categories by final revenue and transaction count and identify highest- and lowest-revenue categories. |
| BR-04 | Analyze revenue and transaction counts by month, quarter, year, weekday, and weekend status. |
| BR-05 | Calculate unique customer counts and, where user_id supports it, repeat-customer and customer-concentration metrics. |
| BR-06 | Report payment-method usage and associated revenue. |
| BR-07 | Compare transaction volume and revenue by discount percentage and discount tier, describing associations without claiming causation. |
| BR-08 | Distribute transactions into low, medium, and high-value orders using documented thresholds or supplied classifications. |
| BR-09 | Publish repeatable reports and dashboard-ready aggregates that explain calculations and limitations. |

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Load dataset/ecommerce_transactions.csv through a reusable Python loading function. |
| FR-02 | Validate required columns, data types, missing values, duplicate records, identifiers, dates, and numeric ranges. |
| FR-03 | Remove exact duplicate transaction records and report duplicate counts. |
| FR-04 | Convert numeric fields safely and retain source values while recording malformed values. |
| FR-05 | Standardize purchase dates and derive year, month, month name, year-month, quarter, day, weekday, and weekend fields. |
| FR-06 | Flag negative prices, invalid discount percentages, outliers, and inconsistent monetary relationships without inventing values. |
| FR-07 | Calculate transaction count, gross value, final revenue, discount amount, average order value, and average discount percentage. |
| FR-08 | Calculate unique customer and product counts. |
| FR-09 | Aggregate revenue and transaction counts by category, product, payment method, discount tier, month, quarter, weekday, and weekend status. |
| FR-10 | Rank categories and products by final revenue and transaction count using explicit sorting rules. |
| FR-11 | Export cleaned data, summary reports, and dashboard JSON or aggregates. |
| FR-12 | Display KPIs and Chart.js visualizations for monthly revenue, categories, payments, discounts, order values, customers, and day type. |
| FR-13 | Filter dashboard views by category and payment method where the data supports it. |
| FR-14 | Include loading, empty-data, and error states instead of presenting missing data as a successful result. |

## 5. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | The pipeline shall be reproducible when run from the project environment. |
| NFR-02 | Monetary calculations shall use consistent INR units and appropriate decimal precision. |
| NFR-03 | Data-processing scripts shall use reusable functions and avoid hidden or unexplained business assumptions. |
| NFR-04 | Reports shall clearly distinguish observed facts, derived metrics, and interpretation. |
| NFR-05 | The dashboard shall remain usable on desktop and responsive screen sizes. |
| NFR-06 | The system shall handle missing, malformed, or empty source data with explicit errors or status messages. |
| NFR-07 | Processing and reporting shall retain auditable counts for missing values, duplicates, and validation failures. |
| NFR-08 | Source data and personal identifiers shall be used only for local project analysis and shall not be published unnecessarily. |
| NFR-09 | The frontend shall load local dashboard data and shall not invent fallback chart values. |
| NFR-10 | Dataset changes shall not require manual changes to report formulas or core aggregation code. |

## 6. Dataset Description

The supplied source dataset must contain or map to these 19 fields:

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

One transaction row represents one observed transaction record. The actual values, date range, data quality, and population coverage can only be reported after the supplied CSV is loaded.

## 7. Main Business Problems

1. **Monthly revenue fluctuations:** determine which months generate changes in revenue and identify periods requiring operational or marketing attention.
2. **High-performing and low-performing categories:** identify the strongest and weakest product categories.
3. **Customer purchasing patterns:** understand purchase frequency and identify repeat purchasing behaviour.
4. **Payment-method usage:** determine the most frequently used payment method and compare revenue across methods.
5. **Discount effectiveness:** evaluate the relationship between discount levels and final sales revenue or transaction volume.
6. **High-value and low-value transactions:** identify order-value segments and their contribution to sales.
7. **Weekday and weekend purchases:** compare transaction counts and revenue by day type.
8. **Customer transaction behaviour:** understand the distribution of transactions among customers and identify concentrated or underrepresented segments.

## 8. Business Analytical Questions

1. What is the total revenue generated?
2. Which month generates the highest revenue?
3. Which product category has the highest sales?
4. Which payment method is most frequently used?
5. What is the average order value?
6. How much discount is provided to customers?
7. Which discount tier is most commonly used?
8. How many unique customers have made purchases?
9. Which weekday generates more transactions?
10. Are weekend transactions higher than weekday transactions?
11. Which category generates the lowest revenue?
12. What is the distribution of low, medium, and high-value orders?
13. How does discount percentage affect final sales revenue?
14. Which quarter generates the highest revenue?
15. What purchasing patterns can be identified from the transaction data?

## 9. Scope

### Included

- Data loading and inspection.
- Data cleaning and preprocessing.
- Exploratory and business-level analysis.
- Revenue, customer, category, payment, discount, weekday, weekend, monthly, and quarterly analysis.
- Tabular and chart outputs.
- Static reports and an interactive dashboard.

### Excluded

- Real-time payment or transaction integration.
- Personal customer identity enrichment.
- Predictive demand or revenue forecasting.
- Causal experimentation or attribution of discount effects.
- Inventory and logistics optimization.
- Fraud detection and authentication.
- Recommendations based on fields or populations absent from the supplied dataset.

## 10. Key Stakeholders

- Executive leadership
- Sales and category management
- Marketing and promotions
- Finance
- Customer analytics
- Operations

## 11. Expected Outcomes

- A cleaner, validated transaction dataset.
- A repeatable Pandas analysis pipeline.
- Verified revenue and discount metrics.
- Ranked category and product performance.
- Monthly, quarterly, weekday, and weekend performance views.
- Customer frequency and transaction-behaviour summaries.
- Payment-method and discount-tier comparisons.
- An interactive dashboard that supports available data filters.
- Traceable findings, assumptions, data-quality observations, and limitations.

## 12. Acceptance Criteria

Milestone 2 is complete when:

1. The business overview, objectives, requirements, non-functional requirements, dataset description, scope, stakeholders, outcomes, problems, and analytical questions are documented.
2. Requirements are traceable to implementation modules and report outputs.
3. No unsupported business result or synthetic dataset is presented as fact.
4. The analytical questions are measurable from the supplied or derived dataset fields.
5. The source CSV is identified as the only valid basis for final findings.
