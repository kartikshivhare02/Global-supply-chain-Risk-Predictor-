"""
Supplier Risk Evaluation Engine combining Analytic Hierarchy Process (AHP)
with Phase 3 Champion Machine Learning Default Risk Classification.
"""

import os
import joblib
import numpy as np
from typing import Dict, Any, List

class SupplierScorer:
    def __init__(self):
        # AHP Pairwise Comparison Matrix across 4 Pillars:
        # 1. Operational (OTIF)
        # 2. Quality (Defect PPM)
        # 3. Financial Health
        # 4. Lead Time Stability
        self.criteria = ['operational_otif', 'quality_defects', 'financial_health', 'lead_time_stability']
        self.ahp_matrix = np.array([
            [1.0,  2.0,  3.0,  3.0],  # Operational
            [0.5,  1.0,  2.0,  2.0],  # Quality
            [0.33, 0.5,  1.0,  1.0],  # Financial
            [0.33, 0.5,  1.0,  1.0]   # Lead Time
        ])
        self.weights = self._calculate_ahp_weights()
        self.ml_model_path = "ml/saved_models/supplier/champion_supplier_risk_model.joblib"
        self.ml_bundle = None
        self._load_ml_model()

    def _load_ml_model(self):
        if os.path.exists(self.ml_model_path):
            try:
                self.ml_bundle = joblib.load(self.ml_model_path)
            except Exception:
                self.ml_bundle = None

    def _calculate_ahp_weights(self) -> Dict[str, float]:
        eigvals, eigvecs = np.linalg.eig(self.ahp_matrix)
        max_idx = np.argmax(eigvals.real)
        principal_vector = eigvecs[:, max_idx].real
        normalized_weights = principal_vector / np.sum(principal_vector)
        return {c: float(w) for c, w in zip(self.criteria, normalized_weights)}

    def evaluate(self, 
                 otif_compliance_pct: float,
                 defect_rate_ppm: float,
                 financial_health_score: float,
                 lead_time_days: float,
                 lead_time_variance: float,
                 single_source_criticality: bool = False) -> Dict[str, Any]:
        
        # Normalize dimensions to a 0-100 Risk Scale (Higher = Riskier)
        op_risk = np.clip((100.0 - otif_compliance_pct) * 2.0, 0.0, 100.0)
        quality_risk = np.clip((defect_rate_ppm / 2000.0) * 100.0, 0.0, 100.0)
        financial_risk = np.clip(100.0 - financial_health_score, 0.0, 100.0)
        lt_risk = np.clip((lead_time_variance / (lead_time_days + 1e-5)) * 300.0, 0.0, 100.0)
        
        # AHP Composite Weighted Score
        composite_score = (
            self.weights['operational_otif'] * op_risk +
            self.weights['quality_defects'] * quality_risk +
            self.weights['financial_health'] * financial_risk +
            self.weights['lead_time_stability'] * lt_risk
        )
        
        if single_source_criticality:
            composite_score = min(100.0, composite_score * 1.25)
            
        composite_score = float(np.round(composite_score, 1))
        
        # Phase 3 ML Model Prediction
        predicted_ml_default_prob = None
        if not self.ml_bundle:
            self._load_ml_model()
        if self.ml_bundle:
            try:
                clf = self.ml_bundle["model"]
                preproc = self.ml_bundle["preprocessor"]
                import pandas as pd
                sample_df = pd.DataFrame([{
                    "otif_compliance_pct": otif_compliance_pct,
                    "defect_rate_ppm": defect_rate_ppm,
                    "financial_health_score": financial_health_score,
                    "lead_time_days": lead_time_days,
                    "lead_time_variance": lead_time_variance,
                    "tier": "Tier 1",
                    "region": "East Asia"
                }])
                X_trans = preproc.transform(sample_df)
                predicted_ml_default_prob = float(np.round(clf.predict_proba(X_trans)[0, 1], 4))
            except Exception:
                predicted_ml_default_prob = float(np.round(composite_score / 100.0, 3))
        else:
            predicted_ml_default_prob = float(np.round(composite_score / 100.0, 3))

        # Risk Categorization
        if composite_score < 30.0:
            category = "Low"
        elif composite_score < 55.0:
            category = "Medium"
        elif composite_score < 75.0:
            category = "High"
        else:
            category = "Critical"
            
        # Prescriptive Mitigation Suggestions
        advice = []
        if op_risk > 50.0:
            advice.append("Implement automated SLA tracking with dynamic safety buffer stock.")
        if quality_risk > 50.0:
            advice.append("Initiate mandatory Supplier Quality Assurance (SQA) audit and quarantine incoming lots.")
        if financial_risk > 50.0:
            advice.append("Monitor D&B credit score closely; explore secondary supplier qualification.")
        if lt_risk > 50.0:
            advice.append("Negotiate vendor-managed inventory (VMI) hub closer to regional transit points.")
        if single_source_criticality:
            advice.append("CRITICAL: Qualify dual-source partner immediately to eliminate single point of failure.")
            
        if not advice:
            advice.append("Supplier performance within target operational benchmarks; continue standard quarterly reviews.")
            
        return {
            "composite_risk_score": composite_score,
            "risk_category": category,
            "predicted_default_risk": predicted_ml_default_prob,
            "ahp_component_weights": self.weights,
            "dimension_scores": {
                "operational_risk": float(np.round(op_risk, 1)),
                "quality_risk": float(np.round(quality_risk, 1)),
                "financial_risk": float(np.round(financial_risk, 1)),
                "lead_time_risk": float(np.round(lt_risk, 1))
            },
            "mitigation_advice": advice
        }

supplier_scorer = SupplierScorer()
