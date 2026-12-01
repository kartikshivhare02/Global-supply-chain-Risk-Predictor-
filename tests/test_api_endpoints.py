"""
Unit and Integration Test Suite for Global Supply Chain Risk Predictor Backend.
Tests ML inference, SHAP explanations, AHP scoring, Digital Twin simulation, and RAG Copilot.
"""

import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "HEALTHY"
    assert "disruption_classifier" in data["ml_models"]

def test_shipment_disruption_prediction_with_shap():
    payload = {
        "shipping_mode": "Standard Class",
        "order_region": "Western Europe",
        "customer_country": "United States",
        "order_item_quantity": 3,
        "product_category": "Consumer Electronics",
        "product_price": 199.99,
        "order_profit_ratio": 0.15,
        "distance_km": 6200.0,
        "weather_hazard_index": 4.5,
        "port_congestion_level": "High"
    }
    response = client.post("/api/v1/shipments/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "risk_probability" in data
    assert 0.0 <= data["risk_probability"] <= 1.0
    assert "top_risk_drivers" in data
    assert len(data["top_risk_drivers"]) > 0
    # Verify TreeSHAP attribution field exists
    assert "attribution" in data["top_risk_drivers"][0]
    assert "direction" in data["top_risk_drivers"][0]

def test_batch_shipment_prediction():
    payload = {
        "shipments": [
            {
                "shipping_mode": "First Class",
                "order_region": "North America",
                "customer_country": "United States",
                "order_item_quantity": 1,
                "product_category": "Semiconductors",
                "product_price": 850.0,
                "order_profit_ratio": 0.25,
                "distance_km": 2500.0,
                "weather_hazard_index": 1.0,
                "port_congestion_level": "Low"
            },
            {
                "shipping_mode": "Standard Class",
                "order_region": "East Asia",
                "customer_country": "China",
                "product_category": "Consumer Electronics",
                "order_item_quantity": 5,
                "product_price": 60.0,
                "order_profit_ratio": -0.05,
                "distance_km": 11500.0,
                "weather_hazard_index": 7.5,
                "port_congestion_level": "Severe"
            }
        ]
    }
    response = client.post("/api/v1/shipments/batch-predict", json=payload)
    if response.status_code != 200:
        print("BATCH ERROR:", response.text)
    assert response.status_code == 200
    data = response.json()
    assert data["total_analyzed"] == 2
    assert len(data["results"]) == 2

def test_supplier_ahp_scoring():
    payload = {
        "supplier_name": "Test Global Fab",
        "country": "Taiwan",
        "tier": "Tier 1",
        "otif_compliance_pct": 88.5,
        "defect_rate_ppm": 450.0,
        "financial_health_score": 75.0,
        "lead_time_days": 30.0,
        "lead_time_variance": 4.0,
        "single_source_criticality": True
    }
    response = client.post("/api/v1/suppliers/evaluate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert 0.0 <= data["composite_risk_score"] <= 100.0
    assert data["risk_category"] in ["Low", "Medium", "High", "Critical"]
    assert "ahp_component_weights" in data

def test_supplier_graph():
    response = client.get("/api/v1/suppliers/graph")
    assert response.status_code == 200
    data = response.json()
    assert len(data["nodes"]) >= 5
    assert len(data["edges"]) >= 4
    assert len(data["bottleneck_suppliers"]) > 0

def test_inventory_forecast():
    payload = {
        "sku": "SKU-TEST-99",
        "warehouse_id": "WH-ROTTERDAM",
        "current_stock": 350,
        "safety_stock_threshold": 150,
        "forecast_days": 30,
        "lead_time_days": 14
    }
    response = client.post("/api/v1/inventory/forecast", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["forecast_trajectory"]) == 30
    assert data["recommended_reorder_point"] > 0
    assert data["economic_order_quantity"] > 0

def test_digital_twin_what_if_simulation():
    payload = {
        "scenario_name": "Suez Canal Closure Test",
        "disrupted_nodes": ["Port of Suez"],
        "duration_days": 10,
        "capacity_reduction_pct": 80.0,
        "fuel_price_surge_pct": 15.0,
        "reroute_available": True
    }
    response = client.post("/api/v1/simulation/what-if", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["delayed_shipments_count"] > 0
    assert data["estimated_revenue_at_risk_usd"] > 0
    assert len(data["mitigation_strategies"]) > 0

def test_external_signals():
    weather_res = client.get("/api/v1/signals/weather-corridors")
    assert weather_res.status_code == 200
    assert len(weather_res.json()) > 0
    
    news_res = client.get("/api/v1/signals/geopolitical-news")
    assert news_res.status_code == 200
    assert len(news_res.json()) > 0

def test_rag_copilot():
    payload = {
        "query": "What is the policy for Port of Rotterdam container delays?"
    }
    response = client.post("/api/v1/copilot/chat", json=payload)
    if response.status_code != 200:
        print("COPILOT ERROR:", response.text)
    assert response.status_code == 200
    data = response.json()
    assert "Rotterdam" in data["answer"] or "escalation" in data["answer"].lower()
    assert len(data["citations"]) > 0
    assert len(data["recommended_actions"]) > 0

def test_rag_copilot_multi_agent_swarm():
    payload = {
        "query": "Analyze the impact of Rotterdam delays and recommend mitigation actions"
    }
    response = client.post("/api/v1/copilot/chat", json=payload)
    if response.status_code != 200:
        print("SWARM ERROR:", response.text)
    assert response.status_code == 200
    data = response.json()
    assert "Multi-Agent Risk Consensus Brief" in data["answer"]
    assert len(data["citations"]) > 0
    assert all("snippet" in c and c["snippet"] for c in data["citations"])
    assert len(data["recommended_actions"]) > 0
