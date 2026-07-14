"""
Feature Engineering Module

This module contains reusable functions to create
calendar, lag, rolling, and expanding features.
"""

import pandas as pd


def create_calendar_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create calendar-based features.
    """
    df = df.copy()

    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Quarter"] = df["Date"].dt.quarter
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)
    df["Day"] = df["Date"].dt.day

    return df


def create_lag_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create lag features based on Weekly Sales.
    """
    df = df.copy()

    df["Lag_1"] = df.groupby("Store")["Weekly_Sales"].shift(1)
    df["Lag_2"] = df.groupby("Store")["Weekly_Sales"].shift(2)
    df["Lag_4"] = df.groupby("Store")["Weekly_Sales"].shift(4)

    return df


def create_rolling_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create rolling statistics using previous observations only.
    """
    df = df.copy()

    sales = df.groupby("Store")["Weekly_Sales"]

    df["Rolling_Mean_4"] = (
        sales.shift(1)
             .rolling(4)
             .mean()
    )

    df["Rolling_Mean_8"] = (
        sales.shift(1)
             .rolling(8)
             .mean()
    )

    df["Rolling_STD_4"] = (
        sales.shift(1)
             .rolling(4)
             .std()
    )

    return df


def create_expanding_feature(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create expanding mean feature.
    """
    df = df.copy()

    df["Expanding_Mean"] = (
        df.groupby("Store")["Weekly_Sales"]
          .shift(1)
          .expanding()
          .mean()
          .reset_index(level=0, drop=True)
    )

    return df


def feature_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Complete feature engineering pipeline.
    """
    df = create_calendar_features(df)
    df = create_lag_features(df)
    df = create_rolling_features(df)
    df = create_expanding_feature(df)

    df = df.dropna().reset_index(drop=True)

    return df