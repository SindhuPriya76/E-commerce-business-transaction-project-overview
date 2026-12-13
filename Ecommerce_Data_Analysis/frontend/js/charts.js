/* Chart.js configuration and chart lifecycle helpers. */

const charts = {};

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
  const options = chartOptions(extra);
  options.scales.y.ticks.callback = (value) => Number(value).toLocaleString("en-IN");
  options.plugins.tooltip.callbacks.label = (context) => {
    const label = context.dataset.label || context.label || "";
    return `${label}: ${Number(context.parsed.y ?? context.parsed).toLocaleString("en-IN")}`;
  };
  return options;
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
