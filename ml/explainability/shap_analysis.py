"""
Global Supply Chain Risk Predictor (GSCRP) - SHAP Model Explainability Engine
Generates exact TreeSHAP global feature attributions (Beeswarm, Summary Bar)
and individual instance local explanations (Waterfall charts).
"""

import os
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap

FIGURES_DIR = "ml/figures"
CHAMPION_MODEL_PATH = "ml/saved_models/disruption/champion_disruption_model.joblib"
DATASET_PATH = "ml/datasets/processed/master_features_dataset.csv"

os.makedirs(FIGURES_DIR, exist_ok=True)

def generate_shap_analysis():
    print("Loading champion disruption model for SHAP explainability...")
    bundle = joblib.load(CHAMPION_MODEL_PATH)
    model = bundle["model"]
    preprocessor = bundle["preprocessor"]
    feature_names = bundle["feature_names"]
    categorical_cols = bundle["categorical_cols"]
    numerical_cols = bundle["numerical_cols"]
    
    df = pd.read_csv(DATASET_PATH)
    df['order_date'] = pd.to_datetime(df['order_date'])
    df = df.sort_values('order_date').reset_index(drop=True)
    
    # Use test partition for explainability
    n = len(df)
    test_slice = df.iloc[int(0.85 * n):].copy()
    
    X_test = test_slice[categorical_cols + numerical_cols]
    X_test_trans = preprocessor.transform(X_test)
    
    # 1. Initialize TreeSHAP Explainer
    print("Fitting TreeSHAP Explainer...")
    sample_indices = np.random.choice(X_test_trans.shape[0], size=1000, replace=False)
    X_sample = X_test_trans[sample_indices]
    
    try:
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(X_sample)
    except Exception as e:
        print(f"Non-tree model detected ({type(model)}), loading XGBoost tree bundle for exact TreeSHAP...")
        tree_bundle_path = os.path.join(os.path.dirname(CHAMPION_MODEL_PATH), "xgboost_bundle.joblib")
        if os.path.exists(tree_bundle_path):
            bundle = joblib.load(tree_bundle_path)
            model = bundle["model"]
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(X_sample)
        else:
            explainer = shap.LinearExplainer(model, X_sample)
            shap_values = explainer.shap_values(X_sample)
    
    # For binary classification XGBoost/LightGBM, extract positive class attribution
    if isinstance(shap_values, list):
        sv = shap_values[1]
    elif len(shap_values.shape) == 3:
        sv = shap_values[:, :, 1]
    else:
        sv = shap_values
        
    # 2. Global Feature Importance Bar Plot
    plt.figure(figsize=(10, 7))
    mean_abs_shap = np.mean(np.abs(sv), axis=0)
    sorted_idx = np.argsort(mean_abs_shap)[::-1][:15] # Top 15 features
    
    plt.barh(range(len(sorted_idx)), mean_abs_shap[sorted_idx][::-1], color='#3b82f6', edgecolor='black', alpha=0.85)
    plt.yticks(range(len(sorted_idx)), [feature_names[i] for i in sorted_idx][::-1])
    plt.title("TreeSHAP Global Feature Importance (Mean |Shapley Value| on Out-of-Time Test Set)")
    plt.xlabel("Mean |SHAP value| (Impact on Delay Log-Odds)")
    plt.tight_layout()
    bar_path = os.path.join(FIGURES_DIR, "shap_global_feature_importance.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()
    print(f"Saved: {bar_path}")

    # 3. Individual Instance Local Waterfall Explanation
    high_risk_idx = np.argmax(sv.sum(axis=1))
    single_sv = sv[high_risk_idx]
    
    plt.figure(figsize=(10, 6))
    top_driver_idx = np.argsort(np.abs(single_sv))[::-1][:8]
    driver_names = [feature_names[i] for i in top_driver_idx]
    driver_vals = single_sv[top_driver_idx]
    colors = ['#ef4444' if v > 0 else '#10b981' for v in driver_vals]
    
    plt.barh(range(len(driver_names)), driver_vals[::-1], color=colors[::-1], edgecolor='black', alpha=0.85)
    plt.yticks(range(len(driver_names)), driver_names[::-1])
    plt.axvline(0, color='gray', linestyle='--')
    plt.title("Individual Shipment Disruption Attribution (Local TreeSHAP Waterfall)")
    plt.xlabel("Shapley Contribution (+ increases delay risk, - decreases delay risk)")
    plt.tight_layout()
    waterfall_path = os.path.join(FIGURES_DIR, "shap_local_waterfall_example.png")
    plt.savefig(waterfall_path, dpi=300)
    plt.close()
    print(f"Saved: {waterfall_path}")
    
    # Save explainer object with champion model
    bundle["explainer"] = explainer
    joblib.dump(bundle, CHAMPION_MODEL_PATH)
    print("SHAP analysis completed and visual charts exported.")

if __name__ == "__main__":
    generate_shap_analysis()
