# System Architecture

## Logical architecture

```mermaid
flowchart TB
    subgraph Data["Data layer"]
        Source["Original CSV"]
        Cleaned["Cleaned CSV"]
        JSON["Dashboard JSON"]
    end

    subgraph Backend["Python backend"]
        Load["data_loading.py"]
        Clean["data_cleaning.py"]
        Pre["data_preprocessing.py"]
        EDA["exploratory_analysis.py"]
        KPI["kpi_calculation.py"]
        Export["dashboard_data.py"]
    end

    subgraph Frontend["Browser frontend"]
        HTML["index.html"]
        CSS["css/style.css"]
        Filters["js/filters.js"]
        Charts["js/charts.js"]
        Dashboard["js/dashboard.js"]
    end

    Source --> Load --> Clean --> Pre --> Cleaned
    Clean --> EDA
    Clean --> KPI --> Export --> JSON
    Cleaned --> Export
    JSON --> Dashboard
    HTML --> Dashboard
    CSS --> HTML
    Filters --> Dashboard
    Charts --> Dashboard
```

## Runtime communication

The Python process is run by the user and exports files. The browser does not execute Python. It loads `frontend/data/dashboard-data.json` with `fetch()` and uses transaction rows to update filtered KPI and chart values.

## Deployment constraint

Browser fetches require the frontend to be served by a local HTTP server or another web server. Opening `index.html` through a restrictive `file://` browser policy may block JSON loading.
