import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, Boolean, DateTime, Text, JSON, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.db.database import Base

def get_utc_now():
    return datetime.now(timezone.utc)

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(50), default="LogisticsManager")  # Admin, LogisticsManager, Analyst, Viewer
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class Supplier(Base):
    __tablename__ = "suppliers"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    supplier_id = Column(String(64), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    country = Column(String(100), nullable=False)
    region = Column(String(100), nullable=False)
    tier = Column(String(20), default="Tier 1")
    otif_compliance_pct = Column(Float, nullable=False)
    defect_rate_ppm = Column(Float, nullable=False)
    financial_health_score = Column(Float, nullable=False)
    lead_time_days = Column(Float, nullable=False)
    lead_time_variance = Column(Float, default=2.0)
    composite_risk_score = Column(Float, default=0.25)
    risk_level = Column(String(20), default="Low")  # Low, Medium, High, Critical
    predicted_default_risk = Column(Float, default=0.05)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class Shipment(Base):
    __tablename__ = "shipments"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tracking_no = Column(String(64), unique=True, index=True, nullable=False)
    origin = Column(String(100), nullable=False)
    destination = Column(String(100), nullable=False)
    shipping_mode = Column(String(50), nullable=False)
    order_region = Column(String(100), nullable=False)
    customer_country = Column(String(100), nullable=False)
    product_category = Column(String(100), nullable=False)
    order_item_quantity = Column(Integer, default=1)
    product_price = Column(Float, default=100.0)
    order_profit_ratio = Column(Float, default=0.15)
    distance_km = Column(Float, default=5000.0)
    weather_hazard_index = Column(Float, default=2.0)
    port_congestion_level = Column(String(20), default="Medium")
    predicted_delay_probability = Column(Float, default=0.20)
    predicted_delay_days = Column(Float, default=0.0)
    risk_level = Column(String(20), default="Low")
    is_disrupted = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class InventoryItem(Base):
    __tablename__ = "inventory_items"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    sku = Column(String(64), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)
    warehouse_id = Column(String(64), index=True, nullable=False)
    current_stock = Column(Integer, nullable=False)
    safety_stock_threshold = Column(Integer, nullable=False)
    reorder_point = Column(Integer, nullable=False)
    lead_time_days = Column(Integer, default=14)
    daily_velocity = Column(Float, default=15.0)
    stockout_risk_score = Column(Float, default=0.10)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class DisruptionAlert(Base):
    __tablename__ = "disruption_alerts"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    alert_type = Column(String(50), nullable=False)  # WEATHER, CONGESTION, GEOPOLITICAL, SUPPLIER, INVENTORY
    severity = Column(String(20), nullable=False)    # LOW, MEDIUM, HIGH, CRITICAL
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    affected_nodes = Column(JSON, default=list)
    is_resolved = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class SimulationScenario(Base):
    __tablename__ = "simulation_scenarios"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    disrupted_nodes = Column(JSON, nullable=False)
    duration_days = Column(Integer, default=14)
    capacity_reduction_pct = Column(Float, default=80.0)
    fuel_price_surge_pct = Column(Float, default=15.0)
    results_json = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)


class ExternalSignal(Base):
    __tablename__ = "external_signals"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    signal_type = Column(String(50), nullable=False)  # WEATHER, NEWS, COMMODITY, PORT
    source = Column(String(100), nullable=False)
    title = Column(String(255), nullable=False)
    severity = Column(String(20), default="INFO")
    impact_score = Column(Float, default=0.0)
    region = Column(String(100), nullable=False)
    published_at = Column(DateTime(timezone=True), default=get_utc_now)
    metadata_json = Column(JSON, default=dict)


class CopilotChatLog(Base):
    __tablename__ = "copilot_chat_logs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String(64), index=True, nullable=False)
    user_query = Column(Text, nullable=False)
    bot_response = Column(Text, nullable=False)
    citations_json = Column(JSON, default=list)
    created_at = Column(DateTime(timezone=True), default=get_utc_now)
