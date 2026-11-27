"""
Training Pipeline for Shipment Disruption Prediction with XGBoost and SHAP.
Enforces strict chronological train/val/test splits to eliminate temporal data leakage.
"""

import os
import joblib
import numpy as np
import pandas as pd
from xgboost import XGBClassifier
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, roc_auc_score, f1_score, confusion_matrix
import shap

def train_disruption_model(dataset_path: str, output_model_path: str):
    print(f"Loading supply chain dataset from {dataset_path}...")
    df = pd.read_csv(dataset_path)
    df['order_date'] = pd.to_datetime(df['order_date'])
    df = df.sort_values('order_date').reset_index(drop=True)
    
    # Feature & Target Definition
    categorical_features = ['shipping_mode', 'order_region', 'product_category', 'port_congestion_level']
    numerical_features = [
        'order_item_quantity', 'product_price', 'order_profit_ratio', 
        'distance_km', 'weather_hazard_index'
    ]
    feature_cols = categorical_features + numerical_features
    target_col = 'late_delivery_risk'
    
    X = df[feature_cols]
    y = df[target_col]
    
    # 1. Strict Chronological Split (70% Train, 15% Validation, 15% Test)
    n = len(df)
    train_end = int(0.70 * n)
    val_end = int(0.85 * n)
    
    X_train, y_train = X.iloc[:train_end], y.iloc[:train_end]
    X_val, y_val = X.iloc[train_end:val_end], y.iloc[train_end:val_end]
    X_test, y_test = X.iloc[val_end:], y.iloc[val_end:]
    
    print(f"Dataset split: Train={len(X_train)} | Val={len(X_val)} | Test={len(X_test)}")
    print(f"Train date range: {df['order_date'].iloc[0]} to {df['order_date'].iloc[train_end-1]}")
    print(f"Test date range: {df['order_date'].iloc[val_end]} to {df['order_date'].iloc[-1]}")
    
    # 2. Scikit-learn Preprocessing Pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_features),
            ('num', StandardScaler(), numerical_features)
        ]
    )
    
    # Fit preprocessor on training data only
    X_train_transformed = preprocessor.fit_transform(X_train)
    X_val_transformed = preprocessor.transform(X_val)
    X_test_transformed = preprocessor.transform(X_test)
    
    # Extract feature names
    cat_names = preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_features).tolist()
    all_feature_names = cat_names + numerical_features
    
    # 3. Model Training: XGBoost Classifier with Early Stopping
    print("Training XGBoost Classifier...")
    model = XGBClassifier(
        n_estimators=300,
        max_depth=5,
        learning_rate=0.05,
        subsample=0.85,
        colsample_bytree=0.85,
        scale_pos_weight=1.0,
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(
        X_train_transformed, y_train,
        eval_set=[(X_val_transformed, y_val)],
        verbose=False
    )
    
    # 4. Out-of-Time Test Evaluation
    y_pred_proba = model.predict_proba(X_test_transformed)[:, 1]
    y_pred = (y_pred_proba >= 0.50).astype(int)
    
    test_roc_auc = roc_auc_score(y_test, y_pred_proba)
    test_f1 = f1_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    
    print("\n================ OUT-OF-TIME TEST SET METRICS ================")
    print(f"ROC-AUC Score: {test_roc_auc:.4f}")
    print(f"F1-Score (Disrupted): {test_f1:.4f}")
    print("Confusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["On-Time", "Delayed"]))
    print("==============================================================")
    
    # 5. Fit TreeSHAP Explainer
    print("Fitting TreeSHAP Explainer for Model Interpretability...")
    explainer = shap.TreeExplainer(model)
    
    # Save Artifact Bundle
    os.makedirs(os.path.dirname(output_model_path), exist_ok=True)
    artifact_bundle = {
        "model": model,
        "preprocessor": preprocessor,
        "explainer": explainer,
        "feature_names": all_feature_names,
        "categorical_features": categorical_features,
        "numerical_features": numerical_features,
        "metrics": {
            "roc_auc": float(test_roc_auc),
            "f1_score": float(test_f1)
        }
    }
    
    joblib.dump(artifact_bundle, output_model_path)
    print(f"Successfully serialized ML artifact bundle to {output_model_path}")

if __name__ == "__main__":
    raw_data_file = "ml_pipeline/data/processed/supply_chain_dataset.csv"
    model_artifact = "backend/app/ml_engine/artifacts/disruption_model.joblib"
    train_disruption_model(raw_data_file, model_artifact)

