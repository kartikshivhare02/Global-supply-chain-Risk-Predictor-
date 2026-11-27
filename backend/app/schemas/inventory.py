from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class InventoryForecastRequest(BaseModel):
    sku: str = Field(..., example="SKU-CHIP-9901")
    warehouse_id: str = Field("WH-ROTTERDAM", example="WH-ROTTERDAM")
    current_stock: int = Field(..., ge=0, example=450)
    safety_stock_threshold: int = Field(..., ge=0, example=200)
    forecast_days: int = Field(30, ge=7, le=90, example=30)
    lead_time_days: int = Field(14, ge=1, example=14)

class ForecastDataPoint(BaseModel):
    date: str
    predicted_demand: float
    lower_bound_95: float
    upper_bound_95: float
    projected_stock_level: float

class InventoryForecastResponse(BaseModel):
    sku: str
    warehouse_id: str
    current_stock: int
    safety_stock_threshold: int
    stockout_predicted: bool
    stockout_date: Optional[str] = None
    days_until_stockout: Optional[int] = None
    recommended_reorder_point: int
    economic_order_quantity: int
    forecast_trajectory: List[ForecastDataPoint]

