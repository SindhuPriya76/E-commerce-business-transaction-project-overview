"use strict";

const DATA_URL = "./data/dashboard-data.json";
const charts = {};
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

function destroyAndCreate(id, config) {
  if (charts[id]) charts[id].destroy();
  charts[id] = new Chart(document.getElementById(id), config);
}

function setKpis(kpis) {
  document.getElementById("kpi-revenue").textContent = formatInr(kpis.total_revenue);
  document.getElementById("kpi-transactions").textContent = kpis.total_transactions.toLocaleString("en-IN");
  document.getElementById("kpi-aov").textContent = formatInr(kpis.average_order_value);
  document.getElementById("kpi-customers").textContent = kpis.total_unique_customers.toLocaleString("en-IN");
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
  selected.months.forEach((value) => {
    const monthName = value.includes("-") ? value.slice(5) : value;
    month.append(new Option(monthName, value));
  });
}

function selectedLabelMatches(label, filterId) {
  const value = document.getElementById(filterId).value;
  return value === "all" || String(label) === value;
}

function applyFilters() {
  if (!payload) return;

  const categoryFilter = document.getElementById("category-filter").value;
  const paymentFilter = document.getElementById("payment-filter").value;
  const yearFilter = document.getElementById("year-filter").value;
  const monthFilter = document.getElementById("month-filter").value;

  let monthly = payload.monthly;
  if (monthFilter !== "all") monthly = monthly.filter((item) => item.month === monthFilter);
  else if (yearFilter !== "all") monthly = monthly.filter((item) => item.month.startsWith(`${yearFilter}-`));

  const categories = categoryFilter === "all"
    ? payload.categories
    : payload.categories.filter((item) => item.label === categoryFilter);
  const paymentRevenue = paymentFilter === "all"
    ? payload.payment_method_revenue
    : payload.payment_method_revenue.filter((item) => item.label === paymentFilter);
  const paymentCounts = paymentFilter === "all"
    ? payload.payment_methods
    : payload.payment_methods.filter((item) => item.label === paymentFilter);

  destroyAndCreate("monthly-chart", {
    type: "line",
    data: {
      labels: monthly.map((item) => item.month),
      datasets: [{
        label: "Monthly Revenue",
        data: monthly.map((item) => item.revenue),
        borderColor: "#3d63dd",
        backgroundColor: "rgba(61,99,221,.12)",
        fill: true,
        tension: 0.35,
      }],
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
      labels: paymentCounts.map((item) => item.label),
      datasets: [{ data: paymentCounts.map((item) => item.count), backgroundColor: ["#3d63dd", "#34b8c8", "#f2b84b", "#36a269", "#8d67bf", "#ef767a"] }],
    },
    options: chartOptions({ scales: {} }),
  });

  destroyAndCreate("discount-chart", {
    type: "bar",
    data: {
      labels: payload.discount_distribution.map((item) => item.label),
      datasets: [{ label: "Transactions", data: payload.discount_distribution.map((item) => item.count), backgroundColor: "#f2b84b", borderRadius: 6 }],
    },
    options: chartOptions({ scales: { x: { grid: { display: false } }, y: { beginAtZero: true } } }),
  });

  destroyAndCreate("order-chart", {
    type: "bar",
    data: {
      labels: payload.order_value_distribution.map((item) => item.label),
      datasets: [{ label: "Transactions", data: payload.order_value_distribution.map((item) => item.count), backgroundColor: "#36a269", borderRadius: 6 }],
    },
    options: chartOptions({ scales: { x: { grid: { display: false } }, y: { beginAtZero: true } } }),
  });

  destroyAndCreate("customer-chart", {
    type: "bar",
    data: {
      labels: payload.customers.top_customers.map((item) => item.customer),
      datasets: [{ label: "Transactions", data: payload.customers.top_customers.map((item) => item.transactions), backgroundColor: "#8d67bf", borderRadius: 6 }],
    },
    options: chartOptions({ scales: { x: { grid: { display: false } }, y: { beginAtZero: true } } }),
  });

  destroyAndCreate("weekday-chart", {
    type: "bar",
    data: {
      labels: payload.weekday_weekend.map((item) => item.label),
      datasets: [{ label: "Revenue", data: payload.weekday_weekend.map((item) => item.revenue), backgroundColor: ["#3d63dd", "#34b8c8"], borderRadius: 8 }],
    },
    options: chartOptions(),
  });

  document.getElementById("status-message").textContent =
    `Showing ${categoryFilter === "all" ? "all categories" : categoryFilter} · ` +
    `${paymentFilter === "all" ? "all payment methods" : paymentFilter}`;
}

async function loadDashboard() {
  const status = document.getElementById("status-message");
  status.textContent = "Loading processed analysis data...";
  try {
    const response = await fetch(DATA_URL, { cache: "no-store" });
    if (!response.ok) throw new Error(`Unable to load ${DATA_URL}`);
    payload = await response.json();
    setKpis(payload.kpis);
    populateFilters(payload.filters);
    applyFilters();
    status.textContent = "Dashboard data loaded successfully.";
  } catch (error) {
    status.textContent = "No dashboard data found. Run the Python pipeline to generate frontend/data/dashboard-data.json.";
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
