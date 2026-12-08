import pandas as pd
from app.config.settings import TOP_COUNTRIES
from app.core.predictor import MentalHealthPredictor
from app.schemas.request_models import StudentData


class MentalHealthService:
    def __init__(self):
        self.predictor = MentalHealthPredictor()
        self.top_countries = TOP_COUNTRIES

    def _group_country(self, country: str) -> str:
        return country if country in self.top_countries else "Other"

    def _build_input_row(self, data: StudentData) -> pd.DataFrame:
        country_group = self._group_country(data.country)

        return pd.DataFrame([{
            'Age': data.age,
            'Gender': data.gender,
            'Country': data.country,
            'Academic_Level': data.academic_level,
            'Most_Used_Platform': data.most_used_platform,
            'Purpose_Of_Use': data.purpose_of_use,
            'Avg_Daily_Usage_Hours': data.avg_daily_usage_hours,
            'Daily_Unlocks': data.daily_unlocks,
            'Study_Hours': data.study_hours,
            'Physical_Activity_Hours': data.physical_activity_hours,
            'Sleep_Hours_Per_Night': data.sleep_hours_per_night,
            'Stress_Level': data.stress_level,
            'Grouped_country': country_group,
        }])

    def get_prediction(self, data: StudentData) -> float:
        input_row = self._build_input_row(data)
        return self.predictor.predict(input_row)
