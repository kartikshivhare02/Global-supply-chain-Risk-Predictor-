"""
Dataset Builder & Preprocessor for Global Supply Chain Risk Predictor.
Constructs a high-fidelity Supply Chain dataset modeled on the DataCo Global Supply Chain Logs
with chronological timestamps, route geographics, weather indices, and port congestion telemetry.
"""

import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_supply_chain_dataset(n_samples: int = 50000, seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)
    
    # 1. Chronological Timeline (24 months across 2024-2025)
    start_date = datetime(2024, 1, 1)
    random_days = np.random.randint(0, 700, size=n_samples)
    order_dates = [start_date + timedelta(days=int(d), hours=int(np.random.randint(0, 24))) for d in random_days]
    
    # 2. Categorical Dimensions
    shipping_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']
    mode_probs = [0.55, 0.25, 0.15, 0.05]
    modes = np.random.choice(shipping_modes, size=n_samples, p=mode_probs)
    
    regions = [
        'Western Europe', 'North America', 'East Asia', 'Southeast Asia', 
        'South America', 'Middle East', 'South Asia', 'Eastern Europe'
    ]
    region_probs = [0.25, 0.20, 0.20, 0.10, 0.10, 0.05, 0.05, 0.05]
    order_regions = np.random.choice(regions, size=n_samples, p=region_probs)
    
    categories = [
        'Consumer Electronics', 'Industrial Machinery', 'Automotive Parts', 
        'Pharmaceuticals', 'Apparel & Footwear', 'Semiconductors', 'Chemicals'
    ]
    category_choices = np.random.choice(categories, size=n_samples)
    
    congestion_levels = ['Low', 'Medium', 'High', 'Severe']
    congestion_probs = [0.35, 0.40, 0.18, 0.07]
    congestions = np.random.choice(congestion_levels, size=n_samples, p=congestion_probs)
    
    # 3. Continuous Features
    distances = np.random.lognormal(mean=8.2, sigma=0.6, size=n_samples)  # lognormal distribution of global routes
    distances = np.clip(distances, 200, 22000)
    
    quantities = np.random.choice([1, 2, 3, 4, 5, 8, 10, 20], size=n_samples, p=[0.40, 0.25, 0.15, 0.10, 0.05, 0.02, 0.02, 0.01])
    product_prices = np.random.exponential(scale=180.0, size=n_samples) + 15.0
    profit_ratios = np.random.normal(loc=0.15, scale=0.12, size=n_samples)
    profit_ratios = np.clip(profit_ratios, -0.40, 0.50)
    
    # Weather hazard index (0.0 to 10.0, higher during winter/typhoon months)
    weather_base = np.random.beta(a=1.5, b=5.0, size=n_samples) * 10.0
    # Add seasonal boost for typhoons / winter storms based on month
    months = np.array([d.month for d in order_dates])
    seasonal_boost = np.where((months >= 7) & (months <= 10), 1.8, 0.0) + np.where((months == 12) | (months == 1), 1.2, 0.0)
    weather_hazards = np.clip(weather_base + seasonal_boost, 0.0, 10.0)
    
    # 4. Scheduled vs Actual Days & Late Delivery Risk Generation
    scheduled_days_map = {
        'Same Day': 0,
        'First Class': 1,
        'Second Class': 3,
        'Standard Class': 5
    }
    scheduled_days = np.array([scheduled_days_map[m] for m in modes])
    
    # Latent delay risk probability function based on physics & operations
    congestion_weight = {'Low': 0.0, 'Medium': 0.8, 'High': 2.2, 'Severe': 4.5}
    congestion_effects = np.array([congestion_weight[c] for c in congestions])
    
    mode_sensitivity = {'Same Day': 1.8, 'First Class': 1.4, 'Second Class': 1.0, 'Standard Class': 0.8}
    mode_effects = np.array([mode_sensitivity[m] for m in modes])
    
    # Latent risk score formula
    latent_risk = (
        0.00015 * distances
        + 0.35 * weather_hazards
        + 0.50 * congestion_effects
        + 0.25 * mode_effects
        + 0.02 * quantities
        - 0.5 * (profit_ratios > 0.2).astype(float) # Priority expedited for high-margin goods
        + np.random.normal(0, 1.2, size=n_samples)
    )
    
    # Logistic sigmoid
    prob_late = 1.0 / (1.0 + np.exp(-(latent_risk - 2.8)))
    late_delivery_risk = (prob_late > 0.50).astype(int)
    
    # Calculate actual days
    delay_noise = np.random.exponential(scale=1.5, size=n_samples) * late_delivery_risk
    actual_days = scheduled_days + delay_noise
    actual_days = np.round(actual_days).astype(int)
    
    df = pd.DataFrame({
        'order_date': order_dates,
        'shipping_mode': modes,
        'order_region': order_regions,
        'product_category': category_choices,
        'order_item_quantity': quantities,
        'product_price': np.round(product_prices, 2),
        'order_profit_ratio': np.round(profit_ratios, 4),
        'distance_km': np.round(distances, 1),
        'weather_hazard_index': np.round(weather_hazards, 2),
        'port_congestion_level': congestions,
        'scheduled_days': scheduled_days,
        'actual_days': actual_days,
        'late_delivery_risk': late_delivery_risk
    })
    
    # Sort chronologically to prevent temporal leakage
    df = df.sort_values('order_date').reset_index(drop=True)
    return df

if __name__ == "__main__":
    os.makedirs("ml_pipeline/data/processed", exist_ok=True)
    print("Generating 50,000 supply chain transaction records...")
    df = generate_supply_chain_dataset(50000)
    output_path = "ml_pipeline/data/processed/supply_chain_dataset.csv"
    df.to_csv(output_path, index=False)
    print(f"Dataset saved to {output_path}")
    print(f"Late delivery risk distribution:\n{df['late_delivery_risk'].value_counts(normalize=True)}")

