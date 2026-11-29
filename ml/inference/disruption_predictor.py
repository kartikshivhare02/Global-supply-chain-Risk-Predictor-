"""
Global Supply Chain Risk Predictor (GSCRP) - Shipment Disruption Inference Service
Loads the trained champion model, validates incoming features, applies saved preprocessing,
and returns structured predictions with local TreeSHAP explanations.
"""

import os
import joblib
import numpy as np
import pandas as pd
from datetime import datetime
from typing import Dict, Any, List

CHAMPION_MODEL_PATH = "ml/saved_models/disruption/champion_disruption_model.joblib"

class DisruptionPredictor:
    def __init__(self, model_path: str = CHAMPION_MODEL_PATH):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model artifact not found at {model_path}. Train model first.")
        self.bundle = joblib.load(model_path)
        self.model = self.bundle["model"]
        self.preprocessor = self.bundle["preprocessor"]
        self.feature_names = self.bundle["feature_names"]
        self.categorical_cols = self.bundle["categorical_cols"]
        self.numerical_cols = self.bundle["numerical_cols"]
        self.explainer = self.bundle.get("explainer", None)

    def predict(self, input_features: Dict[str, Any]) -> Dict[str, Any]:
        # Validate and build DataFrame
        df = pd.DataFrame([input_features])
        
        # Missing column fallback
        for col in self.categorical_cols:
            if col not in df.columns:
                df[col] = "Standard Class" if "mode" in col else "Western Europe"
        for col in self.numerical_cols:
            if col not in df.columns:
                df[col] = 0.0
                
        # Transform features
        X_trans = self.preprocessor.transform(df[self.categorical_cols + self.numerical_cols])
        
        # Probability & Classification
        proba = float(self.model.predict_proba(X_trans)[0, 1])
        is_disrupted = bool(proba >= 0.50)
        
        # Local TreeSHAP Explanation
        explanations = []
        if self.explainer:
            try:
                sv = self.explainer.shap_values(X_trans)
                if isinstance(sv, list):
                    vals = sv[1][0]
                elif len(sv.shape) == 3:
                    vals = sv[0, :, 1]
                else:
                    vals = sv[0]
                    
                top_idx = np.argsort(np.abs(vals))[::-1][:5]
                for idx in top_idx:
                    explanations.append({
                        "feature": self.feature_names[idx],
                        "shapley_attribution": round(float(vals[idx]), 4),
                        "impact_direction": "increases_risk" if vals[idx] > 0 else "decreases_risk"
                    })
            except Exception as e:
                explanations = [{"error": f"SHAP calculation exception: {str(e)}"}]
                
        # Severity Tier
        severity = "CRITICAL" if proba >= 0.75 else ("HIGH" if proba >= 0.55 else ("MEDIUM" if proba >= 0.35 else "LOW"))
        
        return {
            "prediction_type": "shipment_disruption",
            "predicted_class": severity,
            "disruption_flag": is_disrupted,
            "risk_probability": round(proba, 4),
            "model_version": "v1.0.0-champion",
            "top_risk_drivers": explanations,
            "prediction_timestamp": datetime.utcnow().isoformat() + "Z"
        }

disruption_predictor = DisruptionPredictor() if os.path.exists(CHAMPION_MODEL_PATH) else None
