"""
Global Supply Chain Risk Predictor (GSCRP) - Delay Duration Inference Service
Estimates expected fulfillment overrun in calendar days.
"""

import os
import joblib
import numpy as np
import pandas as pd
from datetime import datetime
from typing import Dict, Any

CHAMPION_DELAY_PATH = "ml/saved_models/delay/champion_delay_regressor.joblib"

class DelayPredictor:
    def __init__(self, model_path: str = CHAMPION_DELAY_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Delay model artifact not found at {model_path}.")
        self.bundle = joblib.load(model_path)
        self.model = self.bundle["model"]
        self.preprocessor = self.bundle["preprocessor"]

    def predict_delay(self, input_features: Dict[str, Any]) -> Dict[str, Any]:
        df = pd.DataFrame([input_features])
        X_trans = self.preprocessor.transform(df)
        pred_delay = float(np.clip(self.model.predict(X_trans)[0], 0.0, 30.0))
        
        return {
            "prediction_type": "delay_duration_regression",
            "estimated_delay_days": round(pred_delay, 1),
            "expected_total_transit_days": round(input_features.get("scheduled_days", 4) + pred_delay, 1),
            "model_version": "v1.0.0-delay-regressor",
            "prediction_timestamp": datetime.utcnow().isoformat() + "Z"
        }

delay_predictor = DelayPredictor() if os.path.exists(CHAMPION_DELAY_PATH) else None
