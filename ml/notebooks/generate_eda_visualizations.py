"""
Global Supply Chain Risk Predictor (GSCRP) - EDA Visualizer & Statistical Report Generator
Generates high-resolution statistical charts and figures for the Phase 2 EDA deliverables.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

FIGURES_DIR = "ml/figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['figure.titlesize'] = 14
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10

def generate_eda_figures():
    print("Generating EDA statistical visualizations...")
    
    # Load Master Features
    master_df = pd.read_csv("ml/datasets/processed/master_features_dataset.csv")
    suppliers_df = pd.read_csv("ml/datasets/processed/suppliers_cleaned.csv")
    inv_df = pd.read_csv("ml/datasets/processed/inventory_cleaned.csv")
    weather_df = pd.read_csv("ml/datasets/processed/marine_weather_cleaned.csv")
    market_df = pd.read_csv("ml/datasets/processed/commodity_market_cleaned.csv")

    # Figure 1: Disruption Target Class Distribution & Delay Days Histogram
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    
    # Class Balance Bar Chart
    counts = master_df['shipment_disrupted'].value_counts()
    colors = ['#2b5c8f', '#d9534f']
    axes[0].bar(['On-Time (0)', 'Disrupted (1)'], counts, color=colors, edgecolor='black', alpha=0.85)
    axes[0].set_title("Ground-Truth Target Class Balance (shipment_disrupted)")
    axes[0].set_ylabel("Total Shipments")
    for i, v in enumerate(counts):
        axes[0].text(i, v + 800, f"{v:,} ({v/len(master_df)*100:.1f}%)", ha='center', fontweight='bold')
    axes[0].set_ylim(0, max(counts) * 1.15)
    
    # Delay Days Distribution
    sns.histplot(master_df[master_df['delay_days'] > 0]['delay_days'], bins=15, ax=axes[1], color='#e06d53', kde=True)
    axes[1].set_title("Distribution of Non-Zero Delay Days (Fulfillment Overrun)")
    axes[1].set_xlabel("Delay Duration (Days beyond Scheduled)")
    axes[1].set_ylabel("Frequency")
    
    plt.tight_layout()
    fig1_path = os.path.join(FIGURES_DIR, "fig1_delay_distribution_and_class_balance.png")
    plt.savefig(fig1_path, dpi=300)
    plt.close()
    print(f"Saved: {fig1_path}")

    # Figure 2: Scheduled vs Actual Transit Days by Shipping Mode
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x='shipping_mode', y='actual_days', hue='shipment_disrupted', data=master_df, palette={0: '#337ab7', 1: '#d9534f'}, ax=ax)
    ax.set_title("Actual Transit Days Across Shipping Modes (On-Time vs Disrupted)")
    ax.set_xlabel("Shipping Mode")
    ax.set_ylabel("Actual Transit Duration (Days)")
    ax.legend(title="Disruption Status", labels=["On-Time", "Delayed"])
    plt.tight_layout()
    fig2_path = os.path.join(FIGURES_DIR, "fig2_transit_time_scheduled_vs_actual.png")
    plt.savefig(fig2_path, dpi=300)
    plt.close()
    print(f"Saved: {fig2_path}")

    # Figure 3: Route Distance vs Weather Hazard Impact
    fig, ax = plt.subplots(figsize=(10, 6))
    sample_pts = master_df.sample(n=2500, random_state=42)
    scatter = ax.scatter(
        sample_pts['distance_km'], sample_pts['weather_hazard_index'],
        c=sample_pts['shipment_disrupted'], cmap='coolwarm', alpha=0.6, edgecolors='none'
    )
    ax.set_title("Route Distance vs Weather Hazard Index (Colored by Disruption Status)")
    ax.set_xlabel("Route Distance (km)")
    ax.set_ylabel("Weather Hazard Index (0-10)")
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label("Disruption Flag (0=On-Time, 1=Delayed)")
    plt.tight_layout()
    fig3_path = os.path.join(FIGURES_DIR, "fig3_distance_and_weather_impact_scatter.png")
    plt.savefig(fig3_path, dpi=300)
    plt.close()
    print(f"Saved: {fig3_path}")

    # Figure 4: Supplier OTIF vs Defect PPM
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        x='historical_otif_pct', y='defect_rate_ppm', hue='supplier_default_risk',
        style='tier_level', data=suppliers_df, palette={0: '#2e7d32', 1: '#c62828'}, s=70, ax=ax
    )
    ax.set_title("Supplier OTIF Compliance % vs Defect Rate PPM")
    ax.set_xlabel("Historical On-Time In-Full (OTIF %)")
    ax.set_ylabel("Defect Rate (Parts Per Million)")
    ax.legend(title="Default Risk / Tier")
    plt.tight_layout()
    fig4_path = os.path.join(FIGURES_DIR, "fig4_supplier_otif_vs_defect_ppm.png")
    plt.savefig(fig4_path, dpi=300)
    plt.close()
    print(f"Saved: {fig4_path}")

    # Figure 5: Inventory Depletion & Stockout Timeline
    fig, ax = plt.subplots(figsize=(12, 5))
    sku_data = inv_df[(inv_df['warehouse_id'] == 'WH-ROTTERDAM') & (inv_df['sku_id'] == 'SKU-SEMI-5501')].iloc[:90]
    ax.plot(pd.to_datetime(sku_data['date']), sku_data['closing_stock_units'], label="Closing Stock Level", color='#1976d2', lw=2)
    ax.axhline(sku_data['safety_stock_threshold'].iloc[0], color='#d32f2f', linestyle='--', label="Safety Buffer Threshold")
    ax.set_title("Inventory Depletion Curve: SKU-SEMI-5501 at WH-ROTTERDAM (90-Day Slice)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Stock Units")
    ax.legend()
    plt.tight_layout()
    fig5_path = os.path.join(FIGURES_DIR, "fig5_inventory_demand_and_stockout_timeline.png")
    plt.savefig(fig5_path, dpi=300)
    plt.close()
    print(f"Saved: {fig5_path}")

    # Figure 6: Marine Weather Wind Speed vs Wave Height
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.scatterplot(x='wind_speed_knots', y='wave_height_meters', hue='storm_severity_category', data=weather_df, ax=ax, palette='viridis')
    ax.set_title("Marine Meteorological Risk: Wind Speed vs Wave Height")
    ax.set_xlabel("Wind Speed (Knots)")
    ax.set_ylabel("Significant Wave Height (Meters)")
    plt.tight_layout()
    fig6_path = os.path.join(FIGURES_DIR, "fig6_marine_weather_wind_vs_wave.png")
    plt.savefig(fig6_path, dpi=300)
    plt.close()
    print(f"Saved: {fig6_path}")

    # Figure 7: Commodity Bunker Fuel Price Volatility
    fig, ax1 = plt.subplots(figsize=(12, 5))
    ax2 = ax1.twinx()
    dates = pd.to_datetime(market_df['date'])
    ax1.plot(dates, market_df['bunker_fuel_price_usd_ton'], color='#e65100', label="Bunker Fuel Price ($/ton)")
    ax2.plot(dates, market_df['freight_volatility_index'], color='#7cb342', alpha=0.7, label="Freight Volatility Index")
    ax1.set_title("Global Maritime Bunker Fuel Trends and Volatility Trajectory")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Bunker Fuel ($ USD / Ton)", color='#e65100')
    ax2.set_ylabel("Freight Volatility Index", color='#7cb342')
    plt.tight_layout()
    fig7_path = os.path.join(FIGURES_DIR, "fig7_commodity_bunker_fuel_volatility.png")
    plt.savefig(fig7_path, dpi=300)
    plt.close()
    print(f"Saved: {fig7_path}")

    # Figure 8: Multimodal Correlation Heatmap
    fig, ax = plt.subplots(figsize=(11, 9))
    num_cols = [
        'distance_km', 'weather_hazard_index', 'congestion_severity_index',
        'supplier_otif_pct', 'supplier_defect_ppm', 'supplier_financial_score',
        'bunker_fuel_30d_pct_change', 'freight_volatility_index', 'scheduled_days',
        'actual_days', 'delay_days', 'shipment_disrupted'
    ]
    corr = master_df[num_cols].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar=True, ax=ax, annot_kws={"size": 8})
    ax.set_title("Multimodal Supply Chain Feature Correlation Matrix")
    plt.tight_layout()
    fig8_path = os.path.join(FIGURES_DIR, "fig8_multimodal_correlation_matrix.png")
    plt.savefig(fig8_path, dpi=300)
    plt.close()
    print(f"Saved: {fig8_path}")

    print("All 8 publication-grade statistical figures successfully generated in ml/figures/.")

if __name__ == "__main__":
    generate_eda_figures()
