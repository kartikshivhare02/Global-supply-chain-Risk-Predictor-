"""
Global Supply Chain Risk Predictor (GSCRP) - Demand Forecasting Inference Service
"""

import os
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Any, List

CHAMPION_DEMAND_PATH = "ml/saved_models/demand/champion_demand_forecaster.joblib"

class DemandForecaster:
    def __init__(self, model_path: str = CHAMPION_DEMAND_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Forecaster artifact not found at {model_path}.")
        self.bundle = joblib.load(model_path)
        self.model = self.bundle["model"]
        self.features = self.bundle["features"]

    def forecast_demand(self, recent_history_units: List[float], horizon_days: int = 14) -> Dict[str, Any]:
        # Requires at least 14 days of history
        if len(recent_history_units) < 14:
            recent_history_units = [35.0] * (14 - len(recent_history_units)) + recent_history_units
            
        history = list(recent_history_units)
        forecasts = []
        today = datetime.utcnow()
        
        for d in range(1, horizon_days + 1):
            future_date = today + timedelta(days=d)
            feat = {
                "lag_1": history[-1],
                "lag_7": history[-7],
                "lag_14": history[-14],
                "rolling_mean_7": np.mean(history[-7:]),
                "rolling_std_7": max(1.0, float(np.std(history[-7:]))),
                "day_of_week": future_date.weekday(),
                "month": future_date.month
            }
            feat_df = pd.DataFrame([feat])[self.features]
            pred = float(max(0.0, self.model.predict(feat_df)[0]))
            forecasts.append({
                "date": future_date.strftime("%Y-%m-%d"),
                "projected_demand": round(pred, 1)
            })
            history.append(pred)
            
        return {
            "prediction_type": "autoregressive_demand_forecast",
            "forecast_horizon_days": horizon_days,
            "forecast_trajectory": forecasts,
            "model_version": "v1.0.0-ar-lgbm",
            "prediction_timestamp": datetime.utcnow().isoformat() + "Z"
        }

demand_forecaster = DemandForecaster() if os.path.exists(CHAMPION_DEMAND_PATH) else None
