"""
Global Supply Chain Risk Predictor (GSCRP) - Model Comparison & Benchmark Aggregator
Compiles evaluation metrics across all classification, regression, and forecasting models.
"""

import os
import json
import pandas as pd

REPORT_DIR = "ml/reports"

def compile_model_comparisons():
    disruption_csv = os.path.join(REPORT_DIR, "disruption_model_comparison.csv")
    delay_csv = os.path.join(REPORT_DIR, "delay_regression_comparison.csv")
    supplier_csv = os.path.join(REPORT_DIR, "supplier_model_comparison.csv")
    demand_csv = os.path.join(REPORT_DIR, "demand_forecast_comparison.csv")
    
    summary_rows = []
    
    if os.path.exists(disruption_csv):
        df_disrupt = pd.read_csv(disruption_csv)
        for _, row in df_disrupt.iterrows():
            summary_rows.append({
                "Task": "Shipment Disruption Classification",
                "Model": row["model_name"],
                "Primary_Metric": "ROC-AUC",
                "Primary_Value": row["roc_auc"],
                "Secondary_Metric": "F1-Score",
                "Secondary_Value": row["f1_score"],
                "Notes": f"Accuracy: {row['accuracy']}, Precision: {row['precision']}, Recall: {row['recall']}"
            })
            
    if os.path.exists(delay_csv):
        df_delay = pd.read_csv(delay_csv)
        for _, row in df_delay.iterrows():
            summary_rows.append({
                "Task": "Delay Duration Regression",
                "Model": row["regressor_name"],
                "Primary_Metric": "MAE (Days)",
                "Primary_Value": row["mae_days"],
                "Secondary_Metric": "RMSE (Days)",
                "Secondary_Value": row["rmse_days"],
                "Notes": f"R2 Score: {row['r2_score']}"
            })
            
    if os.path.exists(supplier_csv):
        df_sup = pd.read_csv(supplier_csv)
        for _, row in df_sup.iterrows():
            summary_rows.append({
                "Task": "Supplier Default Risk Classification",
                "Model": row["model_name"],
                "Primary_Metric": "ROC-AUC",
                "Primary_Value": row["roc_auc"],
                "Secondary_Metric": "F1-Score",
                "Secondary_Value": row["f1_score"],
                "Notes": f"Accuracy: {row['accuracy']}"
            })
            
    if os.path.exists(demand_csv):
        df_dem = pd.read_csv(demand_csv)
        for _, row in df_dem.iterrows():
            summary_rows.append({
                "Task": "SKU Demand Forecasting",
                "Model": row["model"],
                "Primary_Metric": "MAE (Units)",
                "Primary_Value": row["mae_units"],
                "Secondary_Metric": "RMSE (Units)",
                "Secondary_Value": row["rmse_units"],
                "Notes": "Evaluated on 60-day out-of-sample horizon"
            })
            
    master_comp = pd.DataFrame(summary_rows)
    master_comp_path = os.path.join(REPORT_DIR, "model_comparison.csv")
    master_comp.to_csv(master_comp_path, index=False)
    print(f"Master model comparison matrix written to {master_comp_path}")
    print(master_comp.to_string())
    return master_comp

if __name__ == "__main__":
    compile_model_comparisons()
