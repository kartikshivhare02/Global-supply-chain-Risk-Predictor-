from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.app.schemas.simulation import (
    WhatIfScenarioRequest,
    SimulationImpactResponse
)
from backend.app.ml_engine.digital_twin import digital_twin_simulator
from backend.app.db.database import get_db
from backend.app.db.models import SimulationScenario

router = APIRouter(prefix="/simulation", tags=["Digital Twin & What-If Sandbox"])

@router.post("/what-if", response_model=SimulationImpactResponse)
def run_what_if_simulation(payload: WhatIfScenarioRequest, db: Session = Depends(get_db)):
    try:
        res = digital_twin_simulator.run_simulation(
            scenario_name=payload.scenario_name,
            disrupted_nodes=payload.disrupted_nodes,
            duration_days=payload.duration_days,
            capacity_reduction_pct=payload.capacity_reduction_pct,
            fuel_price_surge_pct=payload.fuel_price_surge_pct,
            reroute_available=payload.reroute_available
        )
        
        # Persist simulation scenario to DB
        try:
            scenario_rec = SimulationScenario(
                name=payload.scenario_name,
                description=f"Simulated {payload.duration_days}d stress event with {payload.capacity_reduction_pct}% capacity cut on {', '.join(payload.disrupted_nodes)}",
                disrupted_nodes=payload.disrupted_nodes,
                duration_days=payload.duration_days,
                capacity_reduction_pct=payload.capacity_reduction_pct,
                fuel_price_surge_pct=payload.fuel_price_surge_pct,
                results_json=res
            )
            db.add(scenario_rec)
            db.commit()
        except Exception:
            db.rollback()
            
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/scenarios")
def list_saved_scenarios(db: Session = Depends(get_db)):
    scenarios = db.query(SimulationScenario).order_by(SimulationScenario.created_at.desc()).limit(20).all()
    if not scenarios:
        return get_preset_scenarios()
    return scenarios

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
