"""
Global Supply Chain Risk Predictor (GSCRP) - Unsupervised Anomaly Detection Inference Service
"""

import os
import joblib
import pandas as pd
from datetime import datetime
from typing import Dict, Any

CHAMPION_ANOMALY_PATH = "ml/saved_models/anomaly/champion_anomaly_detector.joblib"

class AnomalyDetector:
    def __init__(self, model_path: str = CHAMPION_ANOMALY_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Anomaly detector artifact not found at {model_path}.")
        self.bundle = joblib.load(model_path)
        self.model = self.bundle["model"]
        self.scaler = self.bundle["scaler"]
        self.features = self.bundle["features"]

    def detect_anomaly(self, record: Dict[str, Any]) -> Dict[str, Any]:
        df = pd.DataFrame([record])[self.features]
        scaled = self.scaler.transform(df)
        pred = self.model.predict(scaled)[0] # -1 = Anomaly, 1 = Normal
        score = float(self.model.decision_function(scaled)[0])
        
        is_anomaly = bool(pred == -1)
        
        return {
            "prediction_type": "unsupervised_logistics_anomaly",
            "is_anomaly": is_anomaly,
            "anomaly_score": round(score, 4),
            "severity": "CRITICAL_ANOMALY" if is_anomaly and score < -0.1 else ("ANOMALOUS" if is_anomaly else "NORMAL"),
            "model_version": "v1.0.0-isoforest",
            "prediction_timestamp": datetime.utcnow().isoformat() + "Z"
        }

anomaly_detector = AnomalyDetector() if os.path.exists(CHAMPION_ANOMALY_PATH) else None
