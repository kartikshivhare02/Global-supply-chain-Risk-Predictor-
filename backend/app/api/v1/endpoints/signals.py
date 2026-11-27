from fastapi import APIRouter
from typing import List
from backend.app.schemas.signals import (
    WeatherCorridorAlert,
    GeopoliticalNewsAlert
)
from backend.app.ml_engine.signals_service import signals_service

router = APIRouter(prefix="/signals", tags=["Weather & Geopolitical Intelligence"])

@router.get("/weather-corridors", response_model=List[WeatherCorridorAlert])
def get_weather_alerts():
    return signals_service.get_weather_corridors()

@router.get("/geopolitical-news", response_model=List[GeopoliticalNewsAlert])
def get_geopolitical_news():
    return signals_service.get_geopolitical_news()

