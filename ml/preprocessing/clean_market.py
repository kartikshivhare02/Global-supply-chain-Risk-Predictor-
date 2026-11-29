"""
Global Supply Chain Risk Predictor (GSCRP) - Commodity & Market Index Cleaning Pipeline
"""

import os
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("MarketCleaner")

RAW_INPUT = "ml/datasets/raw/commodity_market_raw.csv"
PROCESSED_OUTPUT = "ml/datasets/processed/commodity_market_cleaned.csv"

def clean_market():
    logger.info(f"Loading raw market dataset from {RAW_INPUT}...")
    df = pd.read_csv(RAW_INPUT)
    
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date').reset_index(drop=True)
    
    # Forward-fill any weekend gaps
    df = df.ffill().bfill()
    
    df['bunker_fuel_price_usd_ton'] = df['bunker_fuel_price_usd_ton'].clip(lower=100.0)
    df['brent_crude_usd_barrel'] = df['brent_crude_usd_barrel'].clip(lower=10.0)
    df['baltic_dry_index'] = df['baltic_dry_index'].clip(lower=200.0)
    
    os.makedirs(os.path.dirname(PROCESSED_OUTPUT), exist_ok=True)
    df.to_csv(PROCESSED_OUTPUT, index=False)
    logger.info(f"Cleaned market dataset saved -> {PROCESSED_OUTPUT} ({len(df)} days)")
    return df

if __name__ == "__main__":
    clean_market()
