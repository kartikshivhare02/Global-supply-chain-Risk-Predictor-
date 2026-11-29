"""
Global Supply Chain Risk Predictor (GSCRP) - Inventory Demand Forecasting Engine
Benchmarks time-series models on SKU daily demand:
1. Naive Seasonal Baseline (Lag-7)
2. Moving Average (7-day window)
3. Autoregressive LightGBM Forecaster with lag and rolling features
"""

import os
import joblib
import logging
import numpy as np
import pandas as pd
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("TrainDemandForecast")

DATASET_PATH = "ml/datasets/processed/inventory_cleaned.csv"
MODEL_DIR = "ml/saved_models/demand"
REPORT_DIR = "ml/reports"

os.makedirs(MODEL_DIR, exist_ok=True)

def train_demand_forecasting():
    logger.info(f"Loading inventory series from {DATASET_PATH}...")
    df = pd.read_csv(DATASET_PATH)
    df['date'] = pd.to_datetime(df['date'])
    
    # Focus on primary benchmark SKU: SKU-SEMI-5501 at WH-ROTTERDAM
    sku_df = df[(df['sku_id'] == 'SKU-SEMI-5501') & (df['warehouse_id'] == 'WH-ROTTERDAM')].sort_values('date').copy()
    
    # 1. Feature Engineering: Lags & Rolling Statistics
    sku_df['lag_1'] = sku_df['daily_demand_units'].shift(1)
    sku_df['lag_7'] = sku_df['daily_demand_units'].shift(7)
    sku_df['lag_14'] = sku_df['daily_demand_units'].shift(14)
    sku_df['rolling_mean_7'] = sku_df['daily_demand_units'].shift(1).rolling(7).mean()
    sku_df['rolling_std_7'] = sku_df['daily_demand_units'].shift(1).rolling(7).std()
    sku_df['day_of_week'] = sku_df['date'].dt.dayofweek
    sku_df['month'] = sku_df['date'].dt.month
    
    sku_clean = sku_df.dropna().reset_index(drop=True)
    
    # 2. Chronological Split (Last 60 days as Out-of-Sample Test)
    test_horizon = 60
    train_data = sku_clean.iloc[:-test_horizon]
    test_data = sku_clean.iloc[-test_horizon:]
    
    features = ['lag_1', 'lag_7', 'lag_14', 'rolling_mean_7', 'rolling_std_7', 'day_of_week', 'month']
    target = 'daily_demand_units'
    
    X_train, y_train = train_data[features], train_data[target]
    X_test, y_test = test_data[features], test_data[target]
    
    # Model 1: Naive Seasonal Baseline (predicts demand from 7 days ago)
    y_naive = test_data['lag_7']
    mae_naive = mean_absolute_error(y_test, y_naive)
    rmse_naive = np.sqrt(mean_squared_error(y_test, y_naive))
    
    # Model 2: Moving Average Baseline (predicts 7-day rolling mean)
    y_ma = test_data['rolling_mean_7']
    mae_ma = mean_absolute_error(y_test, y_ma)
    rmse_ma = np.sqrt(mean_squared_error(y_test, y_ma))
    
    # Model 3: Autoregressive LightGBM Forecaster
    lgbm_forecaster = LGBMRegressor(n_estimators=100, learning_rate=0.05, max_depth=4, random_state=42, verbose=-1)
    lgbm_forecaster.fit(X_train, y_train)
    y_lgbm = lgbm_forecaster.predict(X_test)
    mae_lgbm = mean_absolute_error(y_test, y_lgbm)
    rmse_lgbm = np.sqrt(mean_squared_error(y_test, y_lgbm))
    
    results = [
        {"model": "Seasonal_Naive_Baseline", "mae_units": round(float(mae_naive), 2), "rmse_units": round(float(rmse_naive), 2)},
        {"model": "Moving_Average_7D", "mae_units": round(float(mae_ma), 2), "rmse_units": round(float(rmse_ma), 2)},
        {"model": "Autoregressive_LightGBM", "mae_units": round(float(mae_lgbm), 2), "rmse_units": round(float(rmse_lgbm), 2)}
    ]
    
    print("\n" + "="*70)
    print("        INVENTORY SKU DEMAND FORECASTING BENCHMARK (60-DAY HORIZON)")
    print("="*70)
    for r in results:
        print(f"[{r['model']}] MAE: {r['mae_units']} units | RMSE: {r['rmse_units']} units")
    print("="*70 + "\n")
    
    # Save Champion Forecaster
    bundle = {
        "model": lgbm_forecaster,
        "features": features,
        "sku": "SKU-SEMI-5501",
        "warehouse": "WH-ROTTERDAM",
        "metrics": {"mae": mae_lgbm, "rmse": rmse_lgbm}
    }
    joblib.dump(bundle, os.path.join(MODEL_DIR, "champion_demand_forecaster.joblib"))
    
    comp_df = pd.DataFrame(results).sort_values("mae_units")
    comp_df.to_csv(os.path.join(REPORT_DIR, "demand_forecast_comparison.csv"), index=False)
    return comp_df

if __name__ == "__main__":
    train_demand_forecasting()
