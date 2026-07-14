import pandas as pd


def prepare_time_series(df):
    """
    Aggregate Walmart sales by week.
    """

    ts = (
        df.groupby("Date")["Weekly_Sales"]
        .sum()
        .reset_index()
        .sort_values("Date")
    )

    return ts