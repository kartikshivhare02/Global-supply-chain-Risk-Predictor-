"""
Unit & Integration Test Suite for Phase 3 Machine Learning Models & Inference Services.
"""

import os
import pytest
from ml.inference.disruption_predictor import DisruptionPredictor
from ml.inference.delay_predictor import DelayPredictor
from ml.inference.supplier_risk_predictor import SupplierRiskPredictor
from ml.inference.demand_forecaster import DemandForecaster
from ml.inference.anomaly_detector import AnomalyDetector

@pytest.fixture(scope="module")
def disruption_service():
    return DisruptionPredictor()

@pytest.fixture(scope="module")
def delay_service():
    return DelayPredictor()

@pytest.fixture(scope="module")
def supplier_service():
    return SupplierRiskPredictor()

@pytest.fixture(scope="module")
def demand_service():
    return DemandForecaster()

@pytest.fixture(scope="module")
def anomaly_service():
    return AnomalyDetector()

def test_disruption_predictor_valid_inference(disruption_service):
    sample = {
        "shipping_mode": "Standard Class",
        "order_region": "Western Europe",
        "product_category": "Semiconductors",
        "port_congestion_level": "High",
        "distance_km": 6800.0,
        "order_item_quantity": 4,
        "product_price": 450.0,
        "total_order_value_usd": 1800.0,
        "order_profit_ratio": 0.22,
        "scheduled_days": 4,
        "shipping_mode_priority": 1.0,
        "congestion_severity_index": 2,
        "order_month": 11,
        "order_day_of_week": 3,
        "is_q4_peak_season": 1,
        "historical_region_delay_rate": 0.28,
        "weather_hazard_index": 6.5,
        "supplier_otif_pct": 88.0,
        "supplier_defect_ppm": 450.0,
        "supplier_financial_score": 75.0,
        "supplier_single_source": 1,
        "supplier_lead_time_variance": 4.2,
        "bunker_fuel_price_usd_ton": 580.0,
        "bunker_fuel_30d_pct_change": 5.4,
        "freight_volatility_index": 0.04
    }
    result = disruption_service.predict(sample)
    assert result["prediction_type"] == "shipment_disruption"
    assert "risk_probability" in result
    assert 0.0 <= result["risk_probability"] <= 1.0
    assert result["predicted_class"] in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    assert len(result["top_risk_drivers"]) > 0
    assert "shapley_attribution" in result["top_risk_drivers"][0]

def test_disruption_predictor_handles_missing_keys(disruption_service):
    minimal_sample = {
        "shipping_mode": "First Class",
        "distance_km": 3000.0
    }
    result = disruption_service.predict(minimal_sample)
    assert "risk_probability" in result
    assert 0.0 <= result["risk_probability"] <= 1.0

def test_delay_regressor_valid_inference(delay_service):
    sample = {
        "shipping_mode": "Standard Class",
        "order_region": "Western Europe",
        "product_category": "Industrial Machinery",
        "port_congestion_level": "Severe",
        "distance_km": 8500.0,
        "order_item_quantity": 2,
        "product_price": 950.0,
        "total_order_value_usd": 1900.0,
        "order_profit_ratio": 0.18,
        "scheduled_days": 5,
        "shipping_mode_priority": 1.0,
        "congestion_severity_index": 3,
        "order_month": 10,
        "order_day_of_week": 4,
        "is_q4_peak_season": 1,
        "historical_region_delay_rate": 0.32,
        "weather_hazard_index": 7.8,
        "supplier_otif_pct": 82.0,
        "supplier_defect_ppm": 850.0,
        "supplier_financial_score": 62.0,
        "supplier_single_source": 1,
        "supplier_lead_time_variance": 5.5,
        "bunker_fuel_price_usd_ton": 620.0,
        "bunker_fuel_30d_pct_change": 8.2,
        "freight_volatility_index": 0.06
    }
    result = delay_service.predict_delay(sample)
    assert result["prediction_type"] == "delay_duration_regression"
    assert result["estimated_delay_days"] >= 0.0
    assert result["expected_total_transit_days"] >= 5.0

def test_supplier_risk_predictor(supplier_service):
    vendor = {
        "historical_otif_pct": 74.0,
        "defect_rate_ppm": 1250.0,
        "financial_health_score": 42.0,
        "lead_time_days": 35.0,
        "lead_time_variance": 8.0,
        "single_source_flag": 1,
        "annual_volume_usd": 4500000.0
    }
    result = supplier_service.predict_supplier_risk(vendor)
    assert result["prediction_type"] == "supplier_default_risk"
    assert 0.0 <= result["risk_probability"] <= 1.0
    assert result["risk_tier"] in ["Low", "Medium", "High", "Critical"]

def test_demand_forecaster(demand_service):
    recent_history = [32.0, 35.0, 28.0, 42.0, 50.0, 48.0, 22.0, 30.0, 36.0, 29.0, 44.0, 52.0, 46.0, 25.0]
    result = demand_service.forecast_demand(recent_history, horizon_days=7)
    assert result["prediction_type"] == "autoregressive_demand_forecast"
    assert len(result["forecast_trajectory"]) == 7
    assert result["forecast_trajectory"][0]["projected_demand"] >= 0.0

def test_anomaly_detector(anomaly_service):
    record = {
        "distance_km": 19500.0,
        "weather_hazard_index": 9.5,
        "congestion_severity_index": 3,
        "supplier_otif_pct": 58.0,
        "supplier_defect_ppm": 2800.0,
        "freight_volatility_index": 0.12
    }
    result = anomaly_service.detect_anomaly(record)
    assert result["prediction_type"] == "unsupervised_logistics_anomaly"
    assert "is_anomaly" in result
    assert result["severity"] in ["NORMAL", "ANOMALOUS", "CRITICAL_ANOMALY"]
