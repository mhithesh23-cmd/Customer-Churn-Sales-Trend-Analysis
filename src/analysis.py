"""Reusable helpers for e-commerce sales analysis."""
import pandas as pd

def prepare_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Clean common UCI Online Retail columns and calculate revenue."""
    df = df.copy()
    df.columns = df.columns.str.strip()
    df = df.dropna(subset=["CustomerID", "InvoiceDate"])
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df = df.dropna(subset=["InvoiceDate"])
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    return df
