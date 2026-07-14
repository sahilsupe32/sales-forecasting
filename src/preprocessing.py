"""
Data preprocessing functions.
"""

import pandas as pd


def load_dataset(path):
    """
    Load CSV dataset.
    """
    return pd.read_csv(path)


def convert_date(df):
    """
    Convert Date column to datetime.
    """
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def remove_duplicates(df):
    """
    Remove duplicate rows.
    """
    return df.drop_duplicates()


def check_missing_values(df):
    """
    Return missing values summary.
    """
    return df.isnull().sum()