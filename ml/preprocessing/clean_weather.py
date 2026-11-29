"""
Global Supply Chain Risk Predictor (GSCRP) - Marine Weather Cleaning Pipeline
"""

import os
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("WeatherCleaner")

RAW_INPUT = "ml/datasets/raw/marine_weather_raw.csv"
PROCESSED_OUTPUT = "ml/datasets/processed/marine_weather_cleaned.csv"

def clean_weather():
    logger.info(f"Loading raw marine weather dataset from {RAW_INPUT}...")
    df = pd.read_csv(RAW_INPUT)
    
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['wind_speed_knots'] = df['wind_speed_knots'].clip(lower=0.0, upper=150.0)
    df['wave_height_meters'] = df['wave_height_meters'].clip(lower=0.1, upper=25.0)
    df['tropical_cyclone_flag'] = df['tropical_cyclone_flag'].astype(int)
    
    os.makedirs(os.path.dirname(PROCESSED_OUTPUT), exist_ok=True)
    df.to_csv(PROCESSED_OUTPUT, index=False)
    logger.info(f"Cleaned weather dataset saved -> {PROCESSED_OUTPUT} ({len(df)} records)")
    return df

if __name__ == "__main__":
    clean_weather()
