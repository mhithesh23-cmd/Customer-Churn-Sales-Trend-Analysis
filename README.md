# E-commerce Sales Trend & Customer Analysis

This project analyzes an e-commerce transaction dataset to identify revenue trends, top products, and valuable customer segments.

## Dataset
Place the real transaction dataset in `data/`. The recommended source is the UCI Online Retail dataset. Keep the original dataset and cite its source in your report.

Expected columns (or map the source columns in the notebook):
- InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country

## Analysis
- Data cleaning and missing-value checks
- Revenue calculation (`Quantity * UnitPrice`)
- Monthly revenue trends
- Top products by revenue and quantity
- Top customers by revenue
- Customer segmentation using Recency, Frequency, and Monetary (RFM) metrics
- Visualizations and written insights

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Open `notebooks/sales_analysis.ipynb` in VS Code, select the project's `.venv` kernel, and run cells from top to bottom.

## Important
This starter package does not contain a fabricated dataset. Add the real dataset from the source specified by your course or from UCI before running the analysis.
