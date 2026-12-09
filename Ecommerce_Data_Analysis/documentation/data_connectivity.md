# Data Connectivity

The planned source of truth is `dataset/ecommerce_transactions.csv`. Backend analysis modules will read the CSV through a shared loading function and pass validated Pandas DataFrames to preprocessing and analysis modules.
