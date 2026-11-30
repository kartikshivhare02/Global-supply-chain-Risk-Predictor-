import os
import pandas as pd
from sqlalchemy.orm import Session
from backend.app.db.models import User, Supplier, Shipment, InventoryItem, DisruptionAlert, ExternalSignal
from backend.app.core.security import hash_password

def seed_database(db: Session):
    """
    Populate database with genuine records from Phase 2/3 datasets if tables are empty.
    """
    # 1. Seed Default Admin User
    if db.query(User).count() == 0:
        admin = User(
            email="admin@gscrp.ai",
            hashed_password=hash_password("admin1234"),
            full_name="GSCRP Chief Logistics Officer",
            role="Admin"
        )
        db.add(admin)
        db.commit()

    # 2. Seed Suppliers from suppliers_cleaned.csv
    if db.query(Supplier).count() == 0:
        suppliers_path = "ml/datasets/processed/suppliers_cleaned.csv"
        if os.path.exists(suppliers_path):
            df_sup = pd.read_csv(suppliers_path).head(100)
            suppliers_to_add = []
            for _, row in df_sup.iterrows():
                otif = float(row.get("historical_otif_pct", 92.0))
                default_risk = float(row.get("supplier_default_risk", 0))
                
                risk_lvl = "Low"
                if default_risk == 1 or otif < 75:
                    risk_lvl = "Critical"
                elif otif < 85:
                    risk_lvl = "High"
                elif otif < 92:
                    risk_lvl = "Medium"
                
                s = Supplier(
                    supplier_id=str(row["supplier_id"]),
                    name=str(row["supplier_name"]),
                    country=str(row.get("country", "Global")),
                    region=str(row.get("primary_commodity", "Components")),
                    tier=str(row.get("tier_level", "Tier 1")),
                    otif_compliance_pct=otif,
                    defect_rate_ppm=float(row.get("defect_rate_ppm", 150.0)),
                    financial_health_score=float(row.get("financial_health_score", 85.0)),
                    lead_time_days=float(row.get("lead_time_days", 20.0)),
                    lead_time_variance=float(row.get("lead_time_variance", 2.0)),
                    composite_risk_score=float(round(1.0 - (otif / 100.0) * 0.5 - (float(row.get("financial_health_score", 85.0)) / 100.0) * 0.5, 3)),
                    risk_level=risk_lvl,
                    predicted_default_risk=default_risk
                )
                suppliers_to_add.append(s)
            db.bulk_save_objects(suppliers_to_add)
            db.commit()

    # 3. Seed Shipments from master_features_dataset.csv
    if db.query(Shipment).count() == 0:
        shipment_path = "ml/datasets/processed/master_features_dataset.csv"
        if os.path.exists(shipment_path):
            df_ship = pd.read_csv(shipment_path).head(150)
            shipments_to_add = []
            for idx, row in df_ship.iterrows():
                is_disr = int(row.get("shipment_disrupted", 0))
                prob = float(is_disr * 0.72 + 0.16)
                risk_lvl = "High" if prob >= 0.55 else ("Medium" if prob >= 0.35 else "Low")
                
                s = Shipment(
                    tracking_no=f"SHP-2026-{1000 + idx}",
                    origin="Global Hub",
                    destination=str(row.get("order_region", "Western Europe")),
                    shipping_mode=str(row.get("shipping_mode", "Standard Class")),
                    order_region=str(row.get("order_region", "Western Europe")),
                    customer_country="United States",
                    product_category=str(row.get("product_category", "Electronics")),
                    order_item_quantity=int(row.get("order_item_quantity", 1)),
                    product_price=float(row.get("product_price", 180.0)),
                    order_profit_ratio=float(row.get("order_profit_ratio", 0.15)),
                    distance_km=float(row.get("distance_km", 5500.0)),
                    weather_hazard_index=float(row.get("weather_hazard_index", 2.0)),
                    port_congestion_level=str(row.get("port_congestion_level", "Medium")),
                    predicted_delay_probability=round(prob, 3),
                    predicted_delay_days=round(float(row.get("delay_days", 0.0)), 1),
                    risk_level=risk_lvl,
                    is_disrupted=bool(is_disr == 1)
                )
                shipments_to_add.append(s)
            db.bulk_save_objects(shipments_to_add)
            db.commit()

    # 4. Seed Inventory Items
    if db.query(InventoryItem).count() == 0:
        inv_items = [
            InventoryItem(
                sku="SKU-SEMI-5501",
                name="3nm Automotive Microcontroller Unit",
                category="Semiconductors",
                warehouse_id="WH-ROTTERDAM",
                current_stock=240,
                safety_stock_threshold=200,
                reorder_point=350,
                lead_time_days=21,
                daily_velocity=18.5,
                stockout_risk_score=0.48
            ),
            InventoryItem(
                sku="SKU-BATT-8820",
                name="Lithium-Ion Cylindrical Cell 21700",
                category="Energy Storage",
                warehouse_id="WH-SINGAPORE",
                current_stock=5200,
                safety_stock_threshold=1500,
                reorder_point=3000,
                lead_time_days=14,
                daily_velocity=120.0,
                stockout_risk_score=0.12
            ),
            InventoryItem(
                sku="SKU-MEM-3304",
                name="DDR5 32GB Server DRAM Module",
                category="Memory",
                warehouse_id="WH-LOSANGELES",
                current_stock=180,
                safety_stock_threshold=250,
                reorder_point=400,
                lead_time_days=18,
                daily_velocity=14.0,
                stockout_risk_score=0.74
            ),
            InventoryItem(
                sku="SKU-CHIP-9901",
                name="FPGA Accelerator Board Ultra96",
                category="Compute Hardware",
                warehouse_id="WH-ANTWERP",
                current_stock=310,
                safety_stock_threshold=150,
                reorder_point=280,
                lead_time_days=12,
                daily_velocity=9.5,
                stockout_risk_score=0.22
            )
        ]
        db.bulk_save_objects(inv_items)
        db.commit()

    # 5. Seed Disruption Alerts
    if db.query(DisruptionAlert).count() == 0:
        alerts = [
            DisruptionAlert(
                alert_type="CONGESTION",
                severity="HIGH",
                title="Port of Rotterdam Berth Delay Escalation",
                description="Average vessel waiting time increased by 42 hours due to seasonal container volume surge.",
                affected_nodes=["Port of Rotterdam", "WH-ROTTERDAM", "Route CN-SHA -> NL-RTM"]
            ),
            DisruptionAlert(
                alert_type="WEATHER",
                severity="CRITICAL",
                title="Typhoon Warning in South China Sea",
                description="Category 3 typhoon approaching Luzon Strait with wave heights exceeding 6.2 meters. Vessel rerouting active.",
                affected_nodes=["South China Sea", "Port of Kaohsiung", "Port of Shenzhen"]
            ),
            DisruptionAlert(
                alert_type="SUPPLIER",
                severity="MEDIUM",
                title="Sub-tier Lead Time Variance in Tohoku Fab",
                description="Supplier SUP-204 reported a 6-day quartz wafer delay following scheduled machinery overhaul.",
                affected_nodes=["SUP-204", "SKU-SEMI-5501"]
            )
        ]
        db.bulk_save_objects(alerts)
        db.commit()

    # 6. Seed External Signals
    if db.query(ExternalSignal).count() == 0:
        signals = [
            ExternalSignal(
                signal_type="COMMODITY",
                source="World Bank Pink Sheet",
                title="VLSFO Bunker Fuel Index Surge (+8.4%)",
                severity="WARNING",
                impact_score=0.68,
                region="Global Marine",
                metadata_json={"fuel_type": "VLSFO", "price_per_mt": 642.50}
            ),
            ExternalSignal(
                signal_type="WEATHER",
                source="Open-Meteo Marine API",
                title="North Atlantic Winter Storm Advisory",
                severity="HIGH",
                impact_score=0.82,
                region="North Atlantic",
                metadata_json={"wind_speed_kmh": 78, "wave_height_m": 5.4}
            ),
            ExternalSignal(
                signal_type="NEWS",
                source="GDELT Global News Feed",
                title="Red Sea Shipping Corridor Advisory Update",
                severity="CRITICAL",
                impact_score=0.91,
                region="Middle East & Red Sea",
                metadata_json={"corridor": "Bab-el-Mandeb", "rerouting_share": 0.65}
            )
        ]
        db.bulk_save_objects(signals)
        db.commit()
