"""
Load processed datasets.
"""

import pandas as pd
from src.config import PROCESSED_DATASET


def load_data():
    """
    Load processed Walmart dataset.
    """
    df = pd.read_csv(PROCESSED_DATASET)
    df["Date"] = pd.to_datetime(df["Date"])
    return df