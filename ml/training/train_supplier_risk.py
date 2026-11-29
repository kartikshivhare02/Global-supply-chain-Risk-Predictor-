"""
Global Supply Chain Risk Predictor (GSCRP) - Supplier Risk Machine Learning Model
Trains and evaluates supervised classifiers to predict vendor default risk (supplier_default_risk).
"""

import os
import joblib
import logging
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("TrainSupplierRisk")

SUPPLIERS_PATH = "ml/datasets/processed/suppliers_cleaned.csv"
MODEL_DIR = "ml/saved_models/supplier"
REPORT_DIR = "ml/reports"

os.makedirs(MODEL_DIR, exist_ok=True)

def train_supplier_models():
    logger.info(f"Loading supplier data from {SUPPLIERS_PATH}...")
    df = pd.read_csv(SUPPLIERS_PATH)
    
    feature_cols = [
        'historical_otif_pct', 'defect_rate_ppm', 'financial_health_score',
        'lead_time_days', 'lead_time_variance', 'single_source_flag', 'annual_volume_usd'
    ]
    target_col = 'supplier_default_risk'
    
    X = df[feature_cols]
    y = df[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    models = {
        "Supplier_Logistic_Regression": LogisticRegression(random_state=42),
        "Supplier_Random_Forest": RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42),
        "Supplier_XGBoost": XGBClassifier(n_estimators=120, max_depth=4, learning_rate=0.08, eval_metric="logloss", random_state=42)
    }
    
    results = []
    best_roc = -1.0
    best_bundle = None
    
    for name, clf in models.items():
        clf.fit(X_train_scaled, y_train)
        y_pred = clf.predict(X_test_scaled)
        y_proba = clf.predict_proba(X_test_scaled)[:, 1]
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        roc = roc_auc_score(y_test, y_proba)
        
        results.append({
            "model_name": name,
            "accuracy": round(float(acc), 4),
            "precision": round(float(prec), 4),
            "recall": round(float(rec), 4),
            "f1_score": round(float(f1), 4),
            "roc_auc": round(float(roc), 4)
        })
        
        bundle = {"model": clf, "scaler": scaler, "features": feature_cols}
        joblib.dump(bundle, os.path.join(MODEL_DIR, f"{name.lower()}_bundle.joblib"))
        
        if roc > best_roc:
            best_roc = roc
            best_bundle = bundle
            
    champion_path = os.path.join(MODEL_DIR, "champion_supplier_risk_model.joblib")
    joblib.dump(best_bundle, champion_path)
    logger.info(f"Champion Supplier Model saved -> {champion_path} (ROC-AUC: {best_roc:.4f})")
    
    comp_df = pd.DataFrame(results).sort_values("roc_auc", ascending=False)
    comp_df.to_csv(os.path.join(REPORT_DIR, "supplier_model_comparison.csv"), index=False)
    return comp_df

if __name__ == "__main__":
    train_supplier_models()
