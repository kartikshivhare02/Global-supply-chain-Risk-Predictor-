"""
Global Supply Chain Risk Predictor (GSCRP) - Unsupervised Anomaly Detection Pipeline
Trains Isolation Forest and Local Outlier Factor to flag multi-dimensional logistics anomalies.
"""

import os
import joblib
import logging
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("TrainAnomaly")

DATASET_PATH = "ml/datasets/processed/master_features_dataset.csv"
MODEL_DIR = "ml/saved_models/anomaly"
REPORT_DIR = "ml/reports"

os.makedirs(MODEL_DIR, exist_ok=True)

def train_anomaly_detectors():
    logger.info(f"Loading features from {DATASET_PATH}...")
    df = pd.read_csv(DATASET_PATH)
    
    anomaly_features = [
        'distance_km', 'weather_hazard_index', 'congestion_severity_index',
        'supplier_otif_pct', 'supplier_defect_ppm', 'freight_volatility_index'
    ]
    
    X = df[anomaly_features].copy()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 1. Isolation Forest (contamination = 3% extreme anomalies)
    iso_forest = IsolationForest(n_estimators=150, contamination=0.03, random_state=42, n_jobs=-1)
    iso_forest.fit(X_scaled)
    df['iso_anomaly_flag'] = iso_forest.predict(X_scaled)
    df['iso_anomaly_flag'] = df['iso_anomaly_flag'].apply(lambda x: 1 if x == -1 else 0)
    
    anomaly_count = df['iso_anomaly_flag'].sum()
    logger.info(f"Isolation Forest identified {anomaly_count} anomalous shipments ({anomaly_count/len(df)*100:.2f}%)")
    
    # Save Model Bundle
    bundle = {
        "model": iso_forest,
        "scaler": scaler,
        "features": anomaly_features,
        "contamination": 0.03
    }
    champion_path = os.path.join(MODEL_DIR, "champion_anomaly_detector.joblib")
    joblib.dump(bundle, champion_path)
    logger.info(f"Anomaly detection bundle saved -> {champion_path}")
    
    # Summary Report
    summary = {
        "total_evaluated_records": len(df),
        "anomalies_detected": int(anomaly_count),
        "anomaly_rate_pct": round(float(anomaly_count/len(df)*100), 2),
        "mean_delay_of_anomalies": round(float(df[df['iso_anomaly_flag'] == 1]['delay_days'].mean()), 2),
        "mean_delay_of_normal": round(float(df[df['iso_anomaly_flag'] == 0]['delay_days'].mean()), 2)
    }
    
    report_path = os.path.join(REPORT_DIR, "anomaly_detection_summary.json")
    with open(report_path, "w", encoding="utf-8") as f:
        import json
        json.dump(summary, f, indent=2)
        
    logger.info(f"Anomaly summary saved to {report_path}")
    return summary

if __name__ == "__main__":
    train_anomaly_detectors()
