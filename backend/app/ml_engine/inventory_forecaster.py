"""
Inventory Shortage Forecaster & Safety Stock Optimization Engine.
Integrates Phase 3 Champion Autoregressive LightGBM Demand Forecaster.
"""

import os
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, List

class InventoryForecaster:
    def __init__(self):
        self.model_path = "ml/saved_models/demand/champion_demand_forecaster.joblib"
        self.bundle = None
        self._load_model()

    def _load_model(self):
        if os.path.exists(self.model_path):
            try:
                self.bundle = joblib.load(self.model_path)
            except Exception:
                self.bundle = None

    def forecast(self, 
                 sku: str, 
                 warehouse_id: str, 
                 current_stock: int, 
                 safety_stock_threshold: int,
                 forecast_days: int = 30,
                 lead_time_days: int = 14) -> Dict[str, Any]:
        
        if not self.bundle:
            self._load_model()
            
        today = datetime.now(timezone.utc)
        trajectory = []
        projected_stock = float(current_stock)
        stockout_predicted = False
        stockout_date = None
        days_until_stockout = None
        
        base_demand = 22.0
        if self.bundle and "df_series" in self.bundle:
            df_s = self.bundle["df_series"]
            base_demand = float(df_s["daily_demand"].mean())
        
        recent_demands = [base_demand] * 14
        daily_demands = []
        daily_sigma = base_demand * 0.22
        
        for d in range(1, forecast_days + 1):
            future_date = today + timedelta(days=d)
            day_of_week = future_date.weekday()
            
            pred_demand = base_demand
            if self.bundle and "model" in self.bundle:
                try:
                    feat_dict = {
                        "day_of_week": day_of_week,
                        "day_of_month": future_date.day,
                        "month": future_date.month,
                        "demand_lag_1": recent_demands[-1],
                        "demand_lag_7": recent_demands[-7] if len(recent_demands) >= 7 else base_demand,
                        "demand_lag_14": recent_demands[-14] if len(recent_demands) >= 14 else base_demand,
                        "rolling_mean_7d": float(np.mean(recent_demands[-7:])),
                        "rolling_std_7d": float(np.std(recent_demands[-7:]) + 1e-4),
                        "rolling_mean_14d": float(np.mean(recent_demands[-14:])),
                        "rolling_std_14d": float(np.std(recent_demands[-14:]) + 1e-4),
                    }
                    X_df = pd.DataFrame([feat_dict])
                    pred_demand = float(max(1.0, self.bundle["model"].predict(X_df)[0]))
                except Exception:
                    seasonality = 1.22 if day_of_week in [4, 5] else 0.94
                    pred_demand = base_demand * seasonality
            else:
                seasonality = 1.22 if day_of_week in [4, 5] else 0.94
                pred_demand = base_demand * seasonality

            recent_demands.append(pred_demand)
            daily_demands.append(pred_demand)
            
            lower_bound = max(0.0, float(np.round(pred_demand - 1.96 * daily_sigma, 1)))
            upper_bound = float(np.round(pred_demand + 1.96 * daily_sigma, 1))
            
            projected_stock -= pred_demand
            current_projected = float(np.round(projected_stock, 1))
            
            if not stockout_predicted and current_projected <= safety_stock_threshold:
                stockout_predicted = True
                stockout_date = future_date.strftime("%Y-%m-%d")
                days_until_stockout = d
                
            trajectory.append({
                "date": future_date.strftime("%Y-%m-%d"),
                "predicted_demand": float(np.round(pred_demand, 1)),
                "lower_bound_95": lower_bound,
                "upper_bound_95": upper_bound,
                "projected_stock_level": current_projected
            })
            
        avg_demand = float(np.mean(daily_demands))
        service_factor_z = 1.65
        recommended_safety_stock = int(np.ceil(service_factor_z * np.sqrt(lead_time_days) * daily_sigma))
        reorder_point = int(np.ceil((lead_time_days * avg_demand) + recommended_safety_stock))
        
        annual_demand = avg_demand * 365.0
        eoq = int(np.ceil(np.sqrt((2 * annual_demand * 75.0) / 12.0)))
        
        return {
            "sku": sku,
            "warehouse_id": warehouse_id,
            "current_stock": current_stock,
            "safety_stock_threshold": safety_stock_threshold,
            "stockout_predicted": stockout_predicted,
            "stockout_date": stockout_date,
            "days_until_stockout": days_until_stockout,
            "recommended_reorder_point": reorder_point,
            "economic_order_quantity": eoq,
            "forecast_trajectory": trajectory
        }

inventory_forecaster = InventoryForecaster()
