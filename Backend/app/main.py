from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.prediction_routes import router

app = FastAPI(title="Mental Health Score Predictor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
