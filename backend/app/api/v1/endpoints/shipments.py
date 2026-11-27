from fastapi import APIRouter, HTTPException
from backend.app.schemas.shipments import (
    ShipmentPredictionRequest,
    ShipmentPredictionResponse,
    BatchShipmentPredictionRequest,
    BatchShipmentPredictionResponse
)
from backend.app.ml_engine.disruption_service import disruption_service

router = APIRouter(prefix="/shipments", tags=["Shipment Disruption Prediction"])

@router.post("/predict", response_model=ShipmentPredictionResponse)
def predict_shipment_disruption(payload: ShipmentPredictionRequest):
    try:
        data = payload.model_dump()
        result = disruption_service.predict(data)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@router.post("/batch-predict", response_model=BatchShipmentPredictionResponse)
def batch_predict_shipments(payload: BatchShipmentPredictionRequest):
    try:
        results = []
        high_risk = 0
        total_prob = 0.0
        
        for item in payload.shipments:
            res = disruption_service.predict(item.model_dump())
            results.append(res)
            if res["late_delivery_risk"]:
                high_risk += 1
            total_prob += res["risk_probability"]
            
        n = len(payload.shipments)
        avg_prob = total_prob / max(1, n)
        
        return {
            "total_analyzed": n,
            "high_risk_count": high_risk,
            "average_delay_probability": round(avg_prob, 4),
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch error: {str(e)}")

@router.get("/samples")
def get_sample_manifest():
    return [
        {
            "tracking_no": "SHP-2026-8819",
            "origin": "CN-SHA (Shanghai)",
            "destination": "US-LAX (Los Angeles)",
            "shipping_mode": "Standard Class",
            "order_region": "North America",
            "customer_country": "United States",
            "product_category": "Semiconductors",
            "order_item_quantity": 4,
            "product_price": 540.00,
            "order_profit_ratio": 0.22,
            "distance_km": 10450.0,
            "weather_hazard_index": 6.8,
            "port_congestion_level": "Severe"
        },
        {
            "tracking_no": "SHP-2026-8820",
            "origin": "NL-RTM (Rotterdam)",
            "destination": "US-NYC (New York)",
            "shipping_mode": "First Class",
            "order_region": "Western Europe",
            "customer_country": "United States",
            "product_category": "Consumer Electronics",
            "order_item_quantity": 2,
            "product_price": 320.00,
            "order_profit_ratio": 0.15,
            "distance_km": 5860.0,
            "weather_hazard_index": 2.1,
            "port_congestion_level": "Low"
        },
        {
            "tracking_no": "SHP-2026-8821",
            "origin": "DE-HAM (Hamburg)",
            "destination": "SG-SIN (Singapore)",
            "shipping_mode": "Second Class",
            "order_region": "Western Europe",
            "customer_country": "Singapore",
            "product_category": "Industrial Machinery",
            "order_item_quantity": 1,
            "product_price": 1850.00,
            "order_profit_ratio": 0.28,
            "distance_km": 11200.0,
            "weather_hazard_index": 4.2,
            "port_congestion_level": "High"
        }
    ]

