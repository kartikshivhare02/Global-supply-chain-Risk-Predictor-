from fastapi import APIRouter, HTTPException
from backend.app.schemas.simulation import (
    WhatIfScenarioRequest,
    SimulationImpactResponse
)
from backend.app.ml_engine.digital_twin import digital_twin_simulator

router = APIRouter(prefix="/simulation", tags=["Digital Twin & What-If Sandbox"])

@router.post("/what-if", response_model=SimulationImpactResponse)
def run_what_if_simulation(payload: WhatIfScenarioRequest):
    try:
        res = digital_twin_simulator.run_simulation(
            scenario_name=payload.scenario_name,
            disrupted_nodes=payload.disrupted_nodes,
            duration_days=payload.duration_days,
            capacity_reduction_pct=payload.capacity_reduction_pct,
            fuel_price_surge_pct=payload.fuel_price_surge_pct,
            reroute_available=payload.reroute_available
        )
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/preset-scenarios")
def get_preset_scenarios():
    return [
        {
            "id": "scenario-suez",
            "name": "Suez Canal Transit Blockage",
            "nodes": ["Port of Suez", "Port of Port Said"],
            "duration": 14,
            "capacity_cut": 90.0,
            "fuel_surge": 22.0
        },
        {
            "id": "scenario-rotterdam-strike",
            "name": "Port of Rotterdam Terminal Labor Strike",
            "nodes": ["Port of Rotterdam Container Terminal"],
            "duration": 7,
            "capacity_cut": 75.0,
            "fuel_surge": 10.0
        },
        {
            "id": "scenario-panama-drought",
            "name": "Panama Canal Gatun Lake Low Water Restrictions",
            "nodes": ["Port of Colon", "Port of Balboa"],
            "duration": 30,
            "capacity_cut": 45.0,
            "fuel_surge": 15.0
        }
    ]

