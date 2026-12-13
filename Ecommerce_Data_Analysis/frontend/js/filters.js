/* Filter, grouping, and discount-tier helpers for the dashboard. */

function populateFilters(filters) {
  const category = document.getElementById("category-filter");
  const payment = document.getElementById("payment-filter");
  const year = document.getElementById("year-filter");
  const month = document.getElementById("month-filter");

  category.replaceChildren(new Option("All categories", "all"));
  filters.categories.forEach((value) => category.append(new Option(value, value)));
  payment.replaceChildren(new Option("All methods", "all"));
  filters.payment_methods.forEach((value) => payment.append(new Option(value, value)));
  year.replaceChildren(new Option("All years", "all"));
  filters.years_months.forEach((item) => year.append(new Option(String(item.year), String(item.year))));
  month.replaceChildren(new Option("All months", "all"));
  updateMonthOptions();
}

function updateMonthOptions() {
  const year = document.getElementById("year-filter").value;
  const month = document.getElementById("month-filter");
  month.replaceChildren(new Option("All months", "all"));
  if (year === "all" || !payload) return;
  const selected = payload.filters.years_months.find((item) => String(item.year) === year);
  if (!selected) return;
  selected.months.forEach((value) =>
    month.append(new Option(value.includes("-") ? value.slice(5) : value, value))
  );
}

function sumBy(rows, field, descending = true) {
  const totals = new Map();
  rows.forEach((row) => {
    const key = String(row[field] ?? "Unknown");
    totals.set(key, (totals.get(key) || 0) + Number(row.revenue_inr || 0));
  });
  return [...totals.entries()]
    .map(([label, revenue]) => ({ label, revenue }))
    .sort((a, b) => descending ? b.revenue - a.revenue : a.label.localeCompare(b.label));
}

function countBy(rows, field) {
  const counts = new Map();
  rows.forEach((row) => {
    const key = String(row[field] ?? "Unknown");
    counts.set(key, (counts.get(key) || 0) + 1);
  });
  return [...counts.entries()]
    .map(([label, count]) => ({ label, count }))
    .sort((a, b) => b.count - a.count);
}

function discountTier(row) {
  if (row.discount_tier) return String(row.discount_tier);
  const discount = Number(row.discount_pct || 0);
  if (discount <= 0) return "0%";
  if (discount <= 10) return "0-10%";
  if (discount <= 20) return "10-20%";
  if (discount <= 30) return "20-30%";
  if (discount <= 50) return "30-50%";
  return ">50%";
}
