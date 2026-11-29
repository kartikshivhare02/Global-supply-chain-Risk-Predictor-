"""
Global Supply Chain Risk Predictor (GSCRP) - Inventory Cleaning Pipeline
"""

import os
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("InventoryCleaner")

RAW_INPUT = "ml/datasets/raw/inventory_demand_raw.csv"
PROCESSED_OUTPUT = "ml/datasets/processed/inventory_cleaned.csv"

def clean_inventory():
    logger.info(f"Loading raw inventory dataset from {RAW_INPUT}...")
    df = pd.read_csv(RAW_INPUT)
    
    # 1. Date formatting
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(['warehouse_id', 'sku_id', 'date']).reset_index(drop=True)
    
    # 2. Sanity bounds
    df['daily_demand_units'] = df['daily_demand_units'].clip(lower=0)
    df['closing_stock_units'] = df['closing_stock_units'].clip(lower=0)
    df['safety_stock_threshold'] = df['safety_stock_threshold'].clip(lower=1)
    df['stockout_flag'] = (df['closing_stock_units'] <= 0).astype(int)
    
    # 3. Save
    os.makedirs(os.path.dirname(PROCESSED_OUTPUT), exist_ok=True)
    df.to_csv(PROCESSED_OUTPUT, index=False)
    logger.info(f"Cleaned inventory dataset saved -> {PROCESSED_OUTPUT} ({len(df)} logs)")
    return df

if __name__ == "__main__":
    clean_inventory()
