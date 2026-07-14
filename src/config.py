"""
Central configuration for the Walmart Sales Forecasting project.
"""

from pathlib import Path

# -----------------------------
# Project Directories
# -----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

MODEL_DIR = PROJECT_ROOT / "models"

REPORT_DIR = PROJECT_ROOT / "reports"

SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"

# -----------------------------
# Dataset Paths
# -----------------------------

RAW_DATASET = RAW_DATA_DIR / "Walmart_Sales.csv"

PROCESSED_DATASET = PROCESSED_DATA_DIR / "walmart_features.csv"

# -----------------------------
# Model Paths
# -----------------------------

MODEL_PATH = MODEL_DIR / "xgboost_best.pkl"

FEATURE_PATH = MODEL_DIR / "feature_columns.pkl"

# -----------------------------
# Random Seed
# -----------------------------

RANDOM_STATE = 42