"""
Global Supply Chain Risk Predictor (GSCRP) - Supplier Data Cleaning Pipeline
Validates vendor metrics, normalizes country and tier nomenclatures,
and computes historical reliability distributions.
"""

import os
import json
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("SupplierCleaner")

RAW_INPUT = "ml/datasets/raw/suppliers_raw.csv"
PROCESSED_OUTPUT = "ml/datasets/processed/suppliers_cleaned.csv"

def clean_suppliers():
    logger.info(f"Loading raw suppliers dataset from {RAW_INPUT}...")
    df = pd.read_csv(RAW_INPUT)
    
    # 1. Deduplication
    df = df.drop_duplicates(subset=['supplier_id']).reset_index(drop=True)
    
    # 2. Operational Bounds Validation
    df['historical_otif_pct'] = df['historical_otif_pct'].clip(0.0, 100.0)
    df['defect_rate_ppm'] = df['defect_rate_ppm'].clip(0.0, 10000.0)
    df['financial_health_score'] = df['financial_health_score'].clip(0.0, 100.0)
    df['lead_time_days'] = df['lead_time_days'].clip(1.0, 180.0)
    df['lead_time_variance'] = df['lead_time_variance'].clip(0.0, 50.0)
    df['single_source_flag'] = df['single_source_flag'].astype(int)
    
    # 3. Categorical Normalization
    tier_map = {"Tier 1": "Tier 1", "Tier 2": "Tier 2", "Tier 3": "Tier 3"}
    df['tier_level'] = df['tier_level'].map(tier_map).fillna("Tier 2")
    
    os.makedirs(os.path.dirname(PROCESSED_OUTPUT), exist_ok=True)
    df.to_csv(PROCESSED_OUTPUT, index=False)
    logger.info(f"Cleaned suppliers dataset saved -> {PROCESSED_OUTPUT} ({len(df)} vendors)")
    return df

if __name__ == "__main__":
    clean_suppliers()
