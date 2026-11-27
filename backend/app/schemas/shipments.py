from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class ShipmentPredictionRequest(BaseModel):
    shipping_mode: str = Field(..., example="Standard Class")
    order_region: str = Field(..., example="Western Europe")
    customer_country: str = Field(..., example="United States")
    order_item_quantity: int = Field(1, ge=1, example=2)
    product_category: str = Field(..., example="Consumer Electronics")
    product_price: float = Field(..., gt=0, example=249.99)
    order_profit_ratio: float = Field(..., example=0.18)
    distance_km: float = Field(..., gt=0, example=5820.0)
    weather_hazard_index: float = Field(0.0, ge=0.0, le=10.0, example=3.5)
    port_congestion_level: str = Field("Medium", example="Medium")

class SHAPFeatureContribution(BaseModel):
    feature: str
    value: Any
    attribution: float
    direction: str  # "increases_risk" or "decreases_risk"

class ShipmentPredictionResponse(BaseModel):
    prediction_id: str
    late_delivery_risk: bool
    risk_probability: float
    severity_tier: str
    confidence_interval: List[float]
    top_risk_drivers: List[SHAPFeatureContribution]
    base_value: float
    recommendation: str

class BatchShipmentPredictionRequest(BaseModel):
    shipments: List[ShipmentPredictionRequest]

class BatchShipmentPredictionResponse(BaseModel):
    total_analyzed: int
    high_risk_count: int
    average_delay_probability: float
    results: List[ShipmentPredictionResponse]

