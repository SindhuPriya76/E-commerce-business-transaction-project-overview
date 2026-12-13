# Business Requirements Documentation

## Project objective

Provide reliable, traceable e-commerce sales analysis using actual transaction records.

## Business requirements

- Measure revenue, transactions, average order value, and discounts.
- Compare categories and products.
- Analyze customer repetition and transaction distribution.
- Compare payment methods.
- Analyze discount tiers and effectiveness as associations.
- Analyze low, medium, and high-value orders.
- Compare monthly, quarterly, weekday, and weekend performance.

## Functional requirements

The backend shall load, inspect, clean, preprocess, analyze, and export the source dataset. The frontend shall present KPI cards and interactive Chart.js visualizations with category, payment, year, and month filters.

## Non-functional requirements

The system shall use reproducible calculations, retain audit counts, handle missing data explicitly, use INR consistently, and avoid synthetic fallback values.

## Scope

Included work covers descriptive and diagnostic analysis. Excluded work includes real-time integration, predictive forecasting, causal experimentation, fraud detection, and personal identity enrichment.

## Stakeholders

Executives, sales and category managers, marketing, finance, customer analytics, and operations.

The approved requirements are maintained in [business_requirements.md](../business/business_requirements.md).
