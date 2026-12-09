# Main Business Problems

1. **Limited visibility into revenue drivers**
   - It is unclear which categories and products contribute most to transaction value and which underperform.

2. **Uncertain discount effectiveness**
   - Discounts may increase sales, but the available data must be used to determine whether the final revenue uplift justifies the revenue forgone.

3. **Fragmented time-period analysis**
   - Sales may vary by month, quarter, weekday, or weekend, but no validated pattern is visible in the supplied sample alone.

4. **Weak customer behavior insight**
   - The dataset permits `user_id` analysis, but repeat purchasing, frequency, and customer concentration cannot be assessed until data quality is validated.

5. **Category performance imbalance**
   - Some categories may receive high traffic or transaction volume while contributing comparatively little final revenue.

6. **Payment method underperformance**
   - Payment preferences may differ by category or order value, creating opportunities to optimize checkout and promotions.

7. **Unclear order-value segmentation**
   - It is not known how much revenue comes from low-, medium-, and high-value transactions or whether existing segmentation rules are consistent.

8. **Promotion timing uncertainty**
   - Discount campaigns may be concentrated at ineffective periods; timing should be tested against sales trends and discount tiers.

9. **Data quality risk**
   - Missing, duplicate, out-of-range, or inconsistent records can distort averages and rankings.

10. **Potential metric inconsistency**
    - The relationship between `price_inr`, `discount_pct`, `discount_amount_inr`, and `final_price_inr` must be validated before presenting financial metrics.

## Analysis Priorities

1. Validate and clean the source data.
2. Establish a reconciled final-revenue metric.
3. Identify top categories, products, and users.
4. Compare time-period performance.
5. Evaluate discount tiers and payment methods.
6. Segment order values and customer behavior.
7. Convert validated patterns into measurable recommendations.
