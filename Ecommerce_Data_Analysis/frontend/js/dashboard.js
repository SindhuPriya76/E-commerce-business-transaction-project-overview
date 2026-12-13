"use strict";

const DATA_URL = "./data/dashboard-data.json";
let payload = null;

const inr = new Intl.NumberFormat("en-IN", {
  style: "currency",
  currency: "INR",
  maximumFractionDigits: 0,
});

function formatInr(value) {
  return inr.format(Number(value || 0));
}

function chartOptions(extra = {}) {
  return {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: "bottom", labels: { boxWidth: 12, usePointStyle: true } },
      tooltip: {
        callbacks: {
          label(context) {
            const label = context.dataset.label || context.label || "";
            const value = context.parsed.y ?? context.parsed;
            return `${label}: ${formatInr(value)}`;
          },
        },
      },
    },
    scales: {
      x: { grid: { display: false } },
      y: {
        beginAtZero: true,
        ticks: { callback: (value) => `₹${Number(value).toLocaleString("en-IN")}` },
      },
    },
    ...extra,
  };
}

function countChartOptions(extra = {}) {
  return chartOptions({
    ...extra,
    plugins: {
      legend: { position: "bottom", labels: { boxWidth: 12, usePointStyle: true } },
      tooltip: {
        callbacks: {
          label(context) {
            const label = context.dataset.label || context.label || "";
            return `${label}: ${Number(context.parsed.y ?? context.parsed).toLocaleString("en-IN")}`;
          },
        },
      },
    },
    scales: {
      x: { grid: { display: false } },
      y: {
        beginAtZero: true,
        ticks: { callback: (value) => Number(value).toLocaleString("en-IN") },
      },
    },
  });
}

function circularChartOptions() {
  return {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: "bottom", labels: { boxWidth: 12, usePointStyle: true } },
      tooltip: {
        callbacks: {
          label(context) {
            const label = context.label || context.dataset.label || "";
            return `${label}: ${Number(context.parsed).toLocaleString("en-IN")}`;
          },
        },
      },
    },
  };
}

function destroyAndCreate(id, config) {
  if (charts[id]) charts[id].destroy();
  charts[id] = new Chart(document.getElementById(id), config);
}

function setKpis(kpis) {
  if (!kpis) {
    ["kpi-revenue", "kpi-transactions", "kpi-aov", "kpi-customers", "kpi-discount", "kpi-discount-pct"]
      .forEach((id) => { document.getElementById(id).textContent = "-"; });
    return;
  }
  document.getElementById("kpi-revenue").textContent = formatInr(kpis.total_revenue);
  document.getElementById("kpi-transactions").textContent = Number(kpis.total_transactions).toLocaleString("en-IN");
  document.getElementById("kpi-aov").textContent = formatInr(kpis.average_order_value);
  document.getElementById("kpi-customers").textContent = Number(kpis.total_unique_customers).toLocaleString("en-IN");
  document.getElementById("kpi-discount").textContent = formatInr(kpis.total_discount_amount);
  document.getElementById("kpi-discount-pct").textContent =
    `${Number(kpis.average_discount_percentage).toFixed(2)}%`;
}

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
  if (year === "all") return;
  const selected = payload.filters.years_months.find((item) => String(item.year) === year);
  if (!selected) return;
  selected.months.forEach((value) => month.append(new Option(value.includes("-") ? value.slice(5) : value, value)));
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

function applyFilters() {
  if (!payload) return;

  const categoryFilter = document.getElementById("category-filter").value;
  const paymentFilter = document.getElementById("payment-filter").value;
  const yearFilter = document.getElementById("year-filter").value;
  const monthFilter = document.getElementById("month-filter").value;

  let rows = payload.transactions || [];
  if (categoryFilter !== "all") rows = rows.filter((row) => String(row.category) === categoryFilter);
  if (paymentFilter !== "all") rows = rows.filter((row) => String(row.payment_method) === paymentFilter);
  if (yearFilter !== "all") rows = rows.filter((row) => String(row.order_year) === yearFilter);
  if (monthFilter !== "all") rows = rows.filter((row) => String(row.order_year_month) === monthFilter);

  const revenue = rows.reduce((total, row) => total + Number(row.revenue_inr || 0), 0);
  const discount = rows.reduce((total, row) => total + Number(row.discount_amount_inr || 0), 0);
  const validDiscounts = rows
    .map((row) => Number(row.discount_pct))
    .filter((value) => Number.isFinite(value) && value >= 0 && value <= 100);
  const uniqueCustomers = new Set(
    rows.map((row) => row.user_id).filter((value) => value !== null && value !== undefined)
  ).size;

  setKpis({
    total_revenue: revenue,
    total_transactions: rows.length,
    average_order_value: rows.length ? revenue / rows.length : 0,
    total_unique_customers: uniqueCustomers,
    total_discount_amount: discount,
    average_discount_percentage: validDiscounts.length
      ? validDiscounts.reduce((total, value) => total + value, 0) / validDiscounts.length
      : 0,
  });

  const monthly = sumBy(rows, "order_year_month", false);
  const categories = sumBy(rows, "category");
  const payments = countBy(rows, "payment_method");
  const discountsByTier = countBy(
    rows.map((row) => ({ ...row, discount_tier_label: discountTier(row) })),
    "discount_tier_label"
  );
  const customers = countBy(rows, "user_id").slice(0, 10);
  const quarterData = sumBy(rows, "order_quarter", false);
  const orderValues = countBy(rows, "order_value_category");
  const weekdayRevenue = rows
    .filter((row) => row.is_weekend === false)
    .reduce((total, row) => total + Number(row.revenue_inr || 0), 0);
  const weekendRevenue = rows
    .filter((row) => row.is_weekend === true)
    .reduce((total, row) => total + Number(row.revenue_inr || 0), 0);

  destroyAndCreate("monthly-chart", {
    type: "bar",
    data: {
      labels: monthly.map((item) => item.label),
      datasets: [{ label: "Monthly Revenue", data: monthly.map((item) => item.revenue), backgroundColor: "#3d63dd", borderRadius: 6 }],
    },
    options: chartOptions(),
  });

  const years = [...new Set(rows.map((row) => String(row.order_year ?? "Unknown")))].sort();
  const yearRevenue = years.map((year) => rows
    .filter((row) => String(row.order_year ?? "Unknown") === year)
    .reduce((total, row) => total + Number(row.revenue_inr || 0), 0));
  destroyAndCreate("year-chart", {
    type: "bar",
    data: {
      labels: years,
      datasets: [{ label: "Year Revenue", data: yearRevenue, backgroundColor: "#3d63dd", borderRadius: 6 }],
    },
    options: chartOptions(),
  });

  destroyAndCreate("quarter-chart", {
    type: "bar",
    data: {
      labels: quarterData.map((item) => item.label),
      datasets: [{ label: "Quarter Revenue", data: quarterData.map((item) => item.revenue), backgroundColor: "#34b8c8", borderRadius: 6 }],
    },
    options: chartOptions(),
  });

  destroyAndCreate("category-chart", {
    type: "bar",
    data: {
      labels: categories.map((item) => item.label),
      datasets: [{ label: "Category Revenue", data: categories.map((item) => item.revenue), backgroundColor: "#34b8c8", borderRadius: 6 }],
    },
    options: chartOptions({ indexAxis: "y", scales: { x: { beginAtZero: true, ticks: { callback: (value) => `₹${Number(value).toLocaleString("en-IN")}` } }, y: { grid: { display: false } } } }),
  });

  destroyAndCreate("payment-chart", {
    type: "doughnut",
    data: {
      labels: payments.map((item) => item.label),
      datasets: [{ data: payments.map((item) => item.count), backgroundColor: ["#3d63dd", "#34b8c8", "#f2b84b", "#36a269", "#8d67bf", "#ef767a"] }],
    },
    options: circularChartOptions(),
  });

  destroyAndCreate("discount-chart", {
    type: "bar",
    data: {
      labels: discountsByTier.map((item) => item.label),
      datasets: [{ label: "Transactions", data: discountsByTier.map((item) => item.count), backgroundColor: "#f2b84b", borderRadius: 6 }],
    },
    options: countChartOptions(),
  });

  destroyAndCreate("order-chart", {
    type: "pie",
    data: {
      labels: orderValues.map((item) => item.label),
      datasets: [{ data: orderValues.map((item) => item.count), backgroundColor: ["#3d63dd", "#34b8c8", "#f2b84b", "#36a269", "#8d67bf"] }],
    },
    options: circularChartOptions(),
  });

  destroyAndCreate("customer-chart", {
    type: "bar",
    data: {
      labels: customers.map((item) => item.label),
      datasets: [{ label: "Transactions", data: customers.map((item) => item.count), backgroundColor: "#8d67bf", borderRadius: 6 }],
    },
    options: countChartOptions(),
  });

  destroyAndCreate("weekday-chart", {
    type: "bar",
    data: {
      labels: ["Weekday", "Weekend"],
      datasets: [{ label: "Revenue", data: [weekdayRevenue, weekendRevenue], backgroundColor: ["#3d63dd", "#34b8c8"], borderRadius: 8 }],
    },
    options: chartOptions(),
  });

  document.getElementById("status-message").textContent =
    `Showing ${rows.length.toLocaleString("en-IN")} transactions · ` +
    `${categoryFilter === "all" ? "all categories" : categoryFilter} · ` +
    `${paymentFilter === "all" ? "all payment methods" : paymentFilter}`;
}

async function loadDashboard() {
  const status = document.getElementById("status-message");
  status.textContent = "Loading processed analysis data...";
  try {
    const response = await fetch(`${DATA_URL}?refresh=${Date.now()}`, { cache: "no-store" });
    if (!response.ok) throw new Error(`Unable to load ${DATA_URL} (HTTP ${response.status})`);
    const loadedPayload = await response.json();
    if (!loadedPayload || !Array.isArray(loadedPayload.transactions) || !loadedPayload.kpis || !loadedPayload.filters) {
      throw new Error("Dashboard JSON does not contain the required KPI, filter, and transaction sections.");
    }
    payload = loadedPayload;
    setKpis(payload.kpis);
    populateFilters(payload.filters);
    applyFilters();
  } catch (error) {
    payload = null;
    setKpis(null);
    status.textContent =
      "Dashboard data unavailable. Run the Python pipeline to generate frontend/data/dashboard-data.json and frontend/data/processed_ecommerce.csv.";
    console.error(error);
  }
}

document.getElementById("category-filter").addEventListener("change", applyFilters);
document.getElementById("payment-filter").addEventListener("change", applyFilters);
document.getElementById("year-filter").addEventListener("change", () => {
  updateMonthOptions();
  applyFilters();
});
document.getElementById("month-filter").addEventListener("change", applyFilters);
document.getElementById("refresh-button").addEventListener("click", loadDashboard);

loadDashboard();
