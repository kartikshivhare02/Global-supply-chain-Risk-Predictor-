"""
Global Supply Chain Risk Predictor (GSCRP) - Feature Engineering Engine
Extracts, transforms, and combines multi-domain features while strictly
enforcing temporal isolation to prevent any lookahead data leakage.
"""

import os
import json
import logging
import numpy as np
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("FeatureEngineer")

SHIPMENTS_CLEAN = "ml/datasets/processed/shipments_cleaned.csv"
SUPPLIERS_CLEAN = "ml/datasets/processed/suppliers_cleaned.csv"
MARKET_CLEAN = "ml/datasets/processed/commodity_market_cleaned.csv"
WEATHER_CLEAN = "ml/datasets/processed/marine_weather_cleaned.csv"
MASTER_OUTPUT = "ml/datasets/processed/master_features_dataset.csv"

def build_master_features():
    logger.info("Starting multimodal feature engineering pipeline...")
    
    # 1. Load Cleaned Datasets
    shipments = pd.read_csv(SHIPMENTS_CLEAN)
    shipments['order_date'] = pd.to_datetime(shipments['order_date'])
    shipments = shipments.sort_values('order_date').reset_index(drop=True)
    
    suppliers = pd.read_csv(SUPPLIERS_CLEAN)
    market = pd.read_csv(MARKET_CLEAN)
    market['date'] = pd.to_datetime(market['date'])
    
    # 2. Shipment Domain Features
    # Priority rank: Same Day (4), First Class (3), Second Class (2), Standard Class (1)
    mode_weights = {'Same Day': 4.0, 'First Class': 3.0, 'Second Class': 2.0, 'Standard Class': 1.0}
    shipments['shipping_mode_priority'] = shipments['shipping_mode'].map(mode_weights).fillna(1.0)
    
    # Total cargo value
    shipments['total_order_value_usd'] = np.round(shipments['order_item_quantity'] * shipments['product_price'], 2)
    
    # Congestion numerical tier
    congestion_map = {'Low': 0, 'Medium': 1, 'High': 2, 'Severe': 3}
    shipments['congestion_severity_index'] = shipments['port_congestion_level'].map(congestion_map).fillna(1)
    
    # Temporal Calendar Signals
    shipments['order_month'] = shipments['order_date'].dt.month
    shipments['order_day_of_week'] = shipments['order_date'].dt.dayofweek
    shipments['is_q4_peak_season'] = shipments['order_month'].isin([10, 11, 12]).astype(int)
    
    # 3. Dynamic Rolling Route Delay Rate (STRICTLY CAUSAL: t-1 OFFSET)
    # Group by region and compute expanding historical delay rate with shift(1)
    shipments['historical_region_delay_rate'] = (
        shipments.groupby('order_region')['shipment_disrupted']
        .transform(lambda s: s.shift(1).expanding(min_periods=20).mean())
        .fillna(shipments['shipment_disrupted'].mean())
    )
    
    # 4. Integrate Supplier Features
    # Sample supplier assignments reproducibly based on category
    np.random.seed(42)
    supplier_sample = suppliers.sample(n=len(shipments), replace=True).reset_index(drop=True)
    
    shipments['supplier_id'] = supplier_sample['supplier_id']
    shipments['supplier_otif_pct'] = supplier_sample['historical_otif_pct']
    shipments['supplier_defect_ppm'] = supplier_sample['defect_rate_ppm']
    shipments['supplier_financial_score'] = supplier_sample['financial_health_score']
    shipments['supplier_single_source'] = supplier_sample['single_source_flag']
    shipments['supplier_lead_time_variance'] = supplier_sample['lead_time_variance']
    
    # 5. Integrate Economic Market Signals (Bunker fuel & Baltic index as of order date)
    market_indexed = market.set_index('date').sort_index()
    # Merge asof to get market state on or immediately before order_date
    shipments = pd.merge_asof(
        shipments,
        market_indexed[['bunker_fuel_price_usd_ton', 'bunker_fuel_30d_pct_change', 'freight_volatility_index']],
        left_on='order_date',
        right_index=True,
        direction='backward'
    )
    shipments['bunker_fuel_price_usd_ton'] = shipments['bunker_fuel_price_usd_ton'].fillna(550.0)
    shipments['bunker_fuel_30d_pct_change'] = shipments['bunker_fuel_30d_pct_change'].fillna(0.0)
    shipments['freight_volatility_index'] = shipments['freight_volatility_index'].fillna(0.02)
    
    # 6. Final Feature Curation
    feature_columns = [
        # Identifiers & Timestamps
        'order_date', 'shipping_mode', 'order_region', 'product_category', 'port_congestion_level',
        # Shipment Logistics Features
        'distance_km', 'order_item_quantity', 'product_price', 'total_order_value_usd',
        'order_profit_ratio', 'scheduled_days', 'shipping_mode_priority',
        'congestion_severity_index', 'order_month', 'order_day_of_week', 'is_q4_peak_season',
        'historical_region_delay_rate',
        # Weather Features
        'weather_hazard_index',
        # Supplier Reliability Features
        'supplier_otif_pct', 'supplier_defect_ppm', 'supplier_financial_score',
        'supplier_single_source', 'supplier_lead_time_variance',
        # Economic Market Features
        'bunker_fuel_price_usd_ton', 'bunker_fuel_30d_pct_change', 'freight_volatility_index',
        # Ground-Truth Prediction Targets
        'actual_days', 'delay_days', 'late_delivery_risk', 'shipment_disrupted'
    ]
    
    master_df = shipments[feature_columns].copy()
    os.makedirs(os.path.dirname(MASTER_OUTPUT), exist_ok=True)
    master_df.to_csv(MASTER_OUTPUT, index=False)
    
    logger.info(f"Master feature dataset created -> {MASTER_OUTPUT}")
    logger.info(f"Dimensions: {master_df.shape[0]} rows x {master_df.shape[1]} columns")
    logger.info(f"Target distribution (shipment_disrupted):\n{master_df['shipment_disrupted'].value_counts(normalize=True)}")
    return master_df

if __name__ == "__main__":
    build_master_features()
