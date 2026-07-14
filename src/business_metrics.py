"""
Business KPI calculations for the Walmart Dashboard.
"""

import pandas as pd


def calculate_kpis(df: pd.DataFrame):
    """
    Calculate executive KPIs.
    """

    total_sales = df["Weekly_Sales"].sum()

    average_sales = df["Weekly_Sales"].mean()

    total_stores = df["Store"].nunique()

    best_store = (
        df.groupby("Store")["Weekly_Sales"]
        .mean()
        .idxmax()
    )

    worst_store = (
        df.groupby("Store")["Weekly_Sales"]
        .mean()
        .idxmin()
    )

    return {
        "total_sales": total_sales,
        "average_sales": average_sales,
        "stores": total_stores,
        "best_store": best_store,
        "worst_store": worst_store,
    }