import os
from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Global Supply Chain Risk Predictor"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "*"
    ]
    
    # Model Artifacts
    DISRUPTION_MODEL_PATH: str = "backend/app/ml_engine/artifacts/disruption_model.joblib"
    SUPPLIER_MODEL_PATH: str = "backend/app/ml_engine/artifacts/supplier_model.joblib"
    INVENTORY_MODEL_PATH: str = "backend/app/ml_engine/artifacts/inventory_model.joblib"

    # API Keys & Endpoints
    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "demo-key")
    GDELT_API_BASE: str = "https://api.gdeltproject.org/api/v2"

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()

