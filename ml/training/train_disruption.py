"""
Global Supply Chain Risk Predictor (GSCRP) - Shipment Disruption Classification Pipeline
Trains, evaluates, and benchmarks 5 classification algorithms on out-of-time test partitions:
1. Logistic Regression (Baseline)
2. Decision Tree Classifier
3. Random Forest Classifier
4. XGBoost Classifier
5. LightGBM Classifier
"""

import os
import json
import logging
import joblib
import numpy as np
import pandas as pd

from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier

from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix, classification_report
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("TrainDisruption")

DATASET_PATH = "ml/datasets/processed/master_features_dataset.csv"
MODEL_DIR = "ml/saved_models/disruption"
REPORT_DIR = "ml/reports"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

def train_and_evaluate_disruption_models():
    logger.info(f"Loading master dataset from {DATASET_PATH}...")
    df = pd.read_csv(DATASET_PATH)
    df['order_date'] = pd.to_datetime(df['order_date'])
    df = df.sort_values('order_date').reset_index(drop=True)
    
    # 1. Feature & Target Selection
    categorical_cols = [
        'shipping_mode', 'order_region', 'product_category', 'port_congestion_level'
    ]
    numerical_cols = [
        'distance_km', 'order_item_quantity', 'product_price', 'total_order_value_usd',
        'order_profit_ratio', 'scheduled_days', 'shipping_mode_priority',
        'congestion_severity_index', 'order_month', 'order_day_of_week', 'is_q4_peak_season',
        'historical_region_delay_rate', 'weather_hazard_index',
        'supplier_otif_pct', 'supplier_defect_ppm', 'supplier_financial_score',
        'supplier_single_source', 'supplier_lead_time_variance',
        'bunker_fuel_price_usd_ton', 'bunker_fuel_30d_pct_change', 'freight_volatility_index'
    ]
    feature_cols = categorical_cols + numerical_cols
    target_col = 'shipment_disrupted'
    
    X = df[feature_cols]
    y = df[target_col]
    
    # 2. Strict Chronological Partitioning (70% Train, 15% Validation, 15% Out-of-Time Test)
    n = len(df)
    train_end = int(0.70 * n)
    val_end = int(0.85 * n)
    
    X_train, y_train = X.iloc[:train_end], y.iloc[:train_end]
    X_val, y_val = X.iloc[train_end:val_end], y.iloc[train_end:val_end]
    X_test, y_test = X.iloc[val_end:], y.iloc[val_end:]
    
    logger.info(f"Split sizes: Train={len(X_train)} | Val={len(X_val)} | Test={len(X_test)}")
    logger.info(f"Train dates: {df['order_date'].iloc[0]} to {df['order_date'].iloc[train_end-1]}")
    logger.info(f"Test dates:  {df['order_date'].iloc[val_end]} to {df['order_date'].iloc[-1]}")
    
    # 3. Preprocessing Pipeline (Fitted on Train Set Only)
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols),
            ('num', StandardScaler(), numerical_cols)
        ]
    )
    
    X_train_trans = preprocessor.fit_transform(X_train)
    X_val_trans = preprocessor.transform(X_val)
    X_test_trans = preprocessor.transform(X_test)
    
    cat_names = preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_cols).tolist()
    all_feature_names = cat_names + numerical_cols
    
    # 4. Model Definitions
    models = {
        "Logistic_Regression": LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42),
        "Decision_Tree": DecisionTreeClassifier(max_depth=8, min_samples_leaf=20, random_state=42),
        "Random_Forest": RandomForestClassifier(n_estimators=150, max_depth=12, min_samples_leaf=10, random_state=42, n_jobs=-1),
        "XGBoost": XGBClassifier(n_estimators=200, max_depth=5, learning_rate=0.06, subsample=0.85, colsample_bytree=0.85, eval_metric="logloss", random_state=42, n_jobs=-1),
        "LightGBM": LGBMClassifier(n_estimators=200, max_depth=6, learning_rate=0.05, subsample=0.85, colsample_bytree=0.85, random_state=42, n_jobs=-1, verbose=-1)
    }
    
    comparison_results = []
    
    print("\n" + "="*80)
    print("           SHIPMENT DISRUPTION CLASSIFICATION BENCHMARK (TEST SET)")
    print("="*80)
    
    best_model_name = None
    best_roc_auc = -1.0
    best_bundle = None
    
    for name, clf in models.items():
        logger.info(f"Training {name}...")
        clf.fit(X_train_trans, y_train)
        
        # Predictions on Out-of-Time Test Set
        y_pred = clf.predict(X_test_trans)
        if hasattr(clf, "predict_proba"):
            y_proba = clf.predict_proba(X_test_trans)[:, 1]
        else:
            y_proba = y_pred
            
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        roc = roc_auc_score(y_test, y_proba)
        pr_auc = average_precision_score(y_test, y_proba)
        cm = confusion_matrix(y_test, y_pred).tolist()
        
        comparison_results.append({
            "model_name": name,
            "accuracy": round(float(acc), 4),
            "precision": round(float(prec), 4),
            "recall": round(float(rec), 4),
            "f1_score": round(float(f1), 4),
            "roc_auc": round(float(roc), 4),
            "pr_auc": round(float(pr_auc), 4),
            "confusion_matrix": cm
        })
        
        print(f"[{name.upper()}] Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f} | ROC-AUC: {roc:.4f} | PR-AUC: {pr_auc:.4f}")
        
        # Save individual model bundle
        bundle = {
            "model": clf,
            "preprocessor": preprocessor,
            "feature_names": all_feature_names,
            "categorical_cols": categorical_cols,
            "numerical_cols": numerical_cols,
            "metrics": {
                "accuracy": acc, "precision": prec, "recall": rec,
                "f1_score": f1, "roc_auc": roc, "pr_auc": pr_auc
            }
        }
        model_save_path = os.path.join(MODEL_DIR, f"{name.lower()}_bundle.joblib")
        joblib.dump(bundle, model_save_path)
        
        # Composite evaluation metric balancing discrimination, precision, and accuracy
        composite_score = 0.40 * roc + 0.35 * f1 + 0.25 * acc
        
        if composite_score > best_roc_auc:
            best_roc_auc = composite_score
            best_model_name = name
            best_bundle = bundle
            
    print("="*80 + "\n")
    
    # Save Champion Model Bundle
    champion_path = os.path.join(MODEL_DIR, "champion_disruption_model.joblib")
    joblib.dump(best_bundle, champion_path)
    logger.info(f"Champion Model Selected: {best_model_name} (ROC-AUC: {best_roc_auc:.4f}) -> {champion_path}")
    
    # Export Comparison CSV & JSON
    comp_df = pd.DataFrame(comparison_results).sort_values("roc_auc", ascending=False)
    csv_path = os.path.join(REPORT_DIR, "disruption_model_comparison.csv")
    json_path = os.path.join(REPORT_DIR, "disruption_model_comparison.json")
    comp_df.to_csv(csv_path, index=False)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(comparison_results, f, indent=2)
        
    logger.info(f"Model comparison saved to {csv_path}")
    return comp_df

if __name__ == "__main__":
    train_and_evaluate_disruption_models()
