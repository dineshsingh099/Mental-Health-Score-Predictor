from fastapi import APIRouter
from app.schemas.request_models import StudentData, PredictionResponse
from app.services.mental_health_service import MentalHealthService

router = APIRouter()
service = MentalHealthService()


@router.get('/')
def greet():
    return {'message': 'Hello! Welcome to the Mental Health Prediction API'}


@router.post('/predict', response_model=PredictionResponse)
def predict(data: StudentData):
    score = service.get_prediction(data)
    return PredictionResponse(predicted_mental_health_score=score)
