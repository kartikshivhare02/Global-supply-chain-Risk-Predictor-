"""
Global Supply Chain Risk Predictor (GSCRP) - Supplier Risk Inference Service
"""

import os
import joblib
import pandas as pd
from datetime import datetime
from typing import Dict, Any

CHAMPION_SUPPLIER_PATH = "ml/saved_models/supplier/champion_supplier_risk_model.joblib"

class SupplierRiskPredictor:
    def __init__(self, model_path: str = CHAMPION_SUPPLIER_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Supplier model artifact not found at {model_path}.")
        self.bundle = joblib.load(model_path)
        self.model = self.bundle["model"]
        self.scaler = self.bundle["scaler"]
        self.features = self.bundle["features"]

    def predict_supplier_risk(self, vendor_metrics: Dict[str, Any]) -> Dict[str, Any]:
        df = pd.DataFrame([vendor_metrics])[self.features]
        X_scaled = self.scaler.transform(df)
        proba = float(self.model.predict_proba(X_scaled)[0, 1])
        
        tier = "Critical" if proba >= 0.70 else ("High" if proba >= 0.45 else ("Medium" if proba >= 0.25 else "Low"))
        
        return {
            "prediction_type": "supplier_default_risk",
            "risk_probability": round(proba, 4),
            "risk_tier": tier,
            "default_predicted": bool(proba >= 0.50),
            "model_version": "v1.0.0-supplier-clf",
            "prediction_timestamp": datetime.utcnow().isoformat() + "Z"
        }

supplier_risk_predictor = SupplierRiskPredictor() if os.path.exists(CHAMPION_SUPPLIER_PATH) else None
