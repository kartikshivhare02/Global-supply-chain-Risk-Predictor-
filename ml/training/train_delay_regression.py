"""
Global Supply Chain Risk Predictor (GSCRP) - Delay Duration Regression Pipeline
Trains and compares regression algorithms to estimate fulfillment overrun (in days):
1. Linear Regression (Baseline)
2. Random Forest Regressor
3. XGBoost Regressor
4. LightGBM Regressor
"""

import os
import json
import logging
import joblib
import numpy as np
import pandas as pd

from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("TrainDelayRegression")

DATASET_PATH = "ml/datasets/processed/master_features_dataset.csv"
MODEL_DIR = "ml/saved_models/delay"
REPORT_DIR = "ml/reports"

os.makedirs(MODEL_DIR, exist_ok=True)

def train_and_evaluate_delay_regression():
    logger.info(f"Loading master dataset from {DATASET_PATH}...")
    df = pd.read_csv(DATASET_PATH)
    df['order_date'] = pd.to_datetime(df['order_date'])
    df = df.sort_values('order_date').reset_index(drop=True)
    
    categorical_cols = ['shipping_mode', 'order_region', 'product_category', 'port_congestion_level']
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
    target_col = 'delay_days'
    
    X = df[feature_cols]
    y = df[target_col]
    
    # Chronological Split (70% Train, 15% Val, 15% Test)
    n = len(df)
    train_end = int(0.70 * n)
    val_end = int(0.85 * n)
    
    X_train, y_train = X.iloc[:train_end], y.iloc[:train_end]
    X_val, y_val = X.iloc[train_end:val_end], y.iloc[train_end:val_end]
    X_test, y_test = X.iloc[val_end:], y.iloc[val_end:]
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols),
            ('num', StandardScaler(), numerical_cols)
        ]
    )
    
    X_train_trans = preprocessor.fit_transform(X_train)
    X_test_trans = preprocessor.transform(X_test)
    
    regressors = {
        "Linear_Regression": LinearRegression(),
        "Ridge_Regression": Ridge(alpha=10.0),
        "Random_Forest_Regressor": RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1),
        "XGBoost_Regressor": XGBRegressor(n_estimators=180, max_depth=5, learning_rate=0.06, random_state=42, n_jobs=-1),
        "LightGBM_Regressor": LGBMRegressor(n_estimators=180, max_depth=6, learning_rate=0.05, random_state=42, n_jobs=-1, verbose=-1)
    }
    
    results = []
    print("\n" + "="*80)
    print("           SHIPMENT DELAY DURATION REGRESSION BENCHMARK (TEST SET)")
    print("="*80)
    
    best_name = None
    lowest_mae = float('inf')
    best_bundle = None
    
    for name, reg in regressors.items():
        reg.fit(X_train_trans, y_train)
        y_pred = reg.predict(X_test_trans)
        y_pred = np.clip(y_pred, 0, 30) # Delays are non-negative
        
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        results.append({
            "regressor_name": name,
            "mae_days": round(float(mae), 3),
            "rmse_days": round(float(rmse), 3),
            "r2_score": round(float(r2), 4)
        })
        
        print(f"[{name.upper()}] MAE: {mae:.3f} days | RMSE: {rmse:.3f} days | R²: {r2:.4f}")
        
        bundle = {
            "model": reg,
            "preprocessor": preprocessor,
            "metrics": {"mae": mae, "rmse": rmse, "r2": r2}
        }
        joblib.dump(bundle, os.path.join(MODEL_DIR, f"{name.lower()}_bundle.joblib"))
        
        if mae < lowest_mae:
            lowest_mae = mae
            best_name = name
            best_bundle = bundle
            
    print("="*80 + "\n")
    
    champion_path = os.path.join(MODEL_DIR, "champion_delay_regressor.joblib")
    joblib.dump(best_bundle, champion_path)
    logger.info(f"Champion Regressor: {best_name} (MAE: {lowest_mae:.3f} days) -> {champion_path}")
    
    comp_df = pd.DataFrame(results).sort_values("mae_days")
    comp_df.to_csv(os.path.join(REPORT_DIR, "delay_regression_comparison.csv"), index=False)
    return comp_df

if __name__ == "__main__":
    train_and_evaluate_delay_regression()
