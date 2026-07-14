from src.predictor import SalesPredictor
from src.config import MODEL_PATH, FEATURE_PATH

predictor = SalesPredictor(
    MODEL_PATH,
    FEATURE_PATH
)

print("Model loaded successfully.")