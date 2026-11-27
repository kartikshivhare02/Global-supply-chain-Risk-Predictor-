from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class WeatherCorridorAlert(BaseModel):
    corridor_id: str
    origin_port: str
    destination_port: str
    hazard_type: str  # "Typhoon", "Gale Force Winds", "Dense Fog", "Storm Surge"
    severity_level: str  # "Moderate", "Severe", "Extreme"
    wind_speed_knots: float
    wave_height_meters: float
    estimated_delay_hours: float
    affected_routes_count: int

class GeopoliticalNewsAlert(BaseModel):
    event_id: str
    headline: str
    country_affected: str
    risk_category: str  # "Port Strike", "Customs Embargo", "Canal Disruption", "Conflict"
    sentiment_score: float  # -1.0 to +1.0
    goldstein_scale: float  # -10 to +10 (GDELT conflict scale)
    impact_level: str  # "LOW", "MEDIUM", "HIGH", "CRITICAL"
    source_url: str
    published_date: str

