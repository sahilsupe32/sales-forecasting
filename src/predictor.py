"""
Prediction module.
"""

import pandas as pd
import joblib


class SalesPredictor:

    def __init__(self, model_path, feature_path):

        self.model = joblib.load(model_path)

        self.features = joblib.load(feature_path)

    def predict(self, input_data):

        if isinstance(input_data, dict):

            input_data = pd.DataFrame([input_data])

        input_data = input_data[self.features]

        prediction = self.model.predict(input_data)

        return prediction[0]