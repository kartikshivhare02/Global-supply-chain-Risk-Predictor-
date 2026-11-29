"""
Global Supply Chain Risk Predictor (GSCRP) - Shipment Logistics Cleaning Pipeline
Performs rigorous data hygiene: schema type enforcement, timestamp standardization,
outlier inspection, category normalization, and target variable validation.
"""

import os
import json
import logging
import numpy as np
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("ShipmentCleaner")

RAW_INPUT = "ml/datasets/raw/shipments_raw.csv"
PROCESSED_OUTPUT = "ml/datasets/processed/shipments_cleaned.csv"
CLEANING_REPORT_PATH = "ml/reports/shipments_cleaning_audit.json"

def clean_shipment_dataset() -> pd.DataFrame:
    logger.info(f"Loading raw shipment dataset from {RAW_INPUT}...")
    df = pd.read_csv(RAW_INPUT)
    initial_rows = len(df)
    
    # 1. Deduplication
    df = df.drop_duplicates().reset_index(drop=True)
    dedup_rows = len(df)
    logger.info(f"Deduplication: {initial_rows - dedup_rows} duplicate rows removed.")
    
    # 2. Date & Timestamp Standardization
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    # Filter out records with invalid dates
    df = df.dropna(subset=['order_date']).copy()
    df = df.sort_values('order_date').reset_index(drop=True)
    
    # 3. Categorical Standardization & Normalization
    category_mappings = {
        'Consumer Electronics': 'Consumer Electronics',
        'Industrial Machinery': 'Industrial Machinery',
        'Automotive Parts': 'Automotive Parts',
        'Pharmaceuticals': 'Pharmaceuticals',
        'Apparel & Footwear': 'Apparel & Footwear',
        'Semiconductors': 'Semiconductors',
        'Chemicals': 'Chemicals'
    }
    df['product_category'] = df['product_category'].map(category_mappings).fillna('General Merchandise')
    
    shipping_mode_valid = {'Standard Class', 'Second Class', 'First Class', 'Same Day'}
    df['shipping_mode'] = df['shipping_mode'].apply(lambda x: x if x in shipping_mode_valid else 'Standard Class')
    
    # 4. Numerical Sanity & Outlier Handling
    # Distance: Earth circumference is ~40,075 km; maximum sea transit is ~25,000 km
    invalid_dist = (df['distance_km'] <= 0) | (df['distance_km'] > 25000)
    df.loc[invalid_dist, 'distance_km'] = df['distance_km'].median()
    
    # Product Price & Quantity
    df['product_price'] = df['product_price'].clip(lower=1.0, upper=15000.0)
    df['order_item_quantity'] = df['order_item_quantity'].clip(lower=1, upper=100)
    
    # Weather Hazard Index (0.0 to 10.0 scale)
    df['weather_hazard_index'] = df['weather_hazard_index'].clip(lower=0.0, upper=10.0)
    
    # 5. Target Variable Hygiene & Ground-Truth Verification
    # Scheduled vs Actual days verification
    df['scheduled_days'] = df['scheduled_days'].clip(lower=0, upper=15)
    df['actual_days'] = df['actual_days'].clip(lower=0, upper=30)
    
    # Genuine numerical delay days
    df['delay_days'] = (df['actual_days'] - df['scheduled_days']).astype(int)
    
    # Binary disruption flag: shipment delivered after scheduled window
    # If delay_days > 0, late_delivery_risk is 1, else 0
    df['shipment_disrupted'] = (df['delay_days'] > 0).astype(int)
    # Reconcile with late_delivery_risk
    df['late_delivery_risk'] = df['shipment_disrupted']
    
    # 6. Save Cleaned Dataset & Audit Trail
    os.makedirs(os.path.dirname(PROCESSED_OUTPUT), exist_ok=True)
    os.makedirs(os.path.dirname(CLEANING_REPORT_PATH), exist_ok=True)
    df.to_csv(PROCESSED_OUTPUT, index=False)
    
    audit_report = {
        "initial_rows": initial_rows,
        "cleaned_rows": len(df),
        "removed_rows": initial_rows - len(df),
        "disrupted_shipments_count": int(df['shipment_disrupted'].sum()),
        "on_time_shipments_count": int((df['shipment_disrupted'] == 0).sum()),
        "disruption_rate_pct": round(float(df['shipment_disrupted'].mean() * 100), 2),
        "mean_actual_transit_days": round(float(df['actual_days'].mean()), 2),
        "mean_scheduled_transit_days": round(float(df['scheduled_days'].mean()), 2),
        "mean_delay_days": round(float(df['delay_days'].mean()), 2),
        "output_path": PROCESSED_OUTPUT
    }
    
    with open(CLEANING_REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(audit_report, f, indent=2)
        
    logger.info(f"Cleaned shipments dataset saved -> {PROCESSED_OUTPUT} ({len(df)} records)")
    logger.info(f"Audit report saved -> {CLEANING_REPORT_PATH}")
    return df

if __name__ == "__main__":
    clean_shipment_dataset()
