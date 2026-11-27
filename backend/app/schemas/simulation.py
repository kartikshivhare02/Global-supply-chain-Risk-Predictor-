from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class WhatIfScenarioRequest(BaseModel):
    scenario_name: str = Field(..., example="Suez Canal Closure")
    disrupted_nodes: List[str] = Field(..., example=["Port of Suez", "Port of Rotterdam"])
    duration_days: int = Field(14, ge=1, le=180, example=14)
    capacity_reduction_pct: float = Field(80.0, ge=0.0, le=100.0, example=85.0)
    fuel_price_surge_pct: float = Field(15.0, ge=0.0, example=20.0)
    reroute_available: bool = Field(True)

class SimulationImpactResponse(BaseModel):
    scenario_name: str
    duration_days: int
    delayed_shipments_count: int
    critical_stockouts_count: int
    estimated_revenue_at_risk_usd: float
    additional_freight_cost_usd: float
    mean_lead_time_increase_days: float
    highest_impact_categories: List[str]
    mitigation_strategies: List[str]

