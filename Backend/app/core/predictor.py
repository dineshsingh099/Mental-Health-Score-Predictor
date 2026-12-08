import joblib
import pandas as pd
from app.config.settings import MODEL_PATH


class MentalHealthPredictor:
    def __init__(self, model_path: str = MODEL_PATH):
        self.model = joblib.load(model_path)

    def predict(self, input_row: pd.DataFrame) -> float:
        prediction = self.model.predict(input_row)[0]
        return round(float(prediction), 2)
