from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.app.schemas.shipments import (
    ShipmentPredictionRequest,
    ShipmentPredictionResponse,
    BatchShipmentPredictionRequest,
    BatchShipmentPredictionResponse
)
from backend.app.ml_engine.disruption_service import disruption_service
from backend.app.db.database import get_db
from backend.app.db.models import Shipment

router = APIRouter(prefix="/shipments", tags=["Shipment Disruption Prediction"])

@router.get("/")
def list_shipments(
    risk_level: Optional[str] = None,
    shipping_mode: Optional[str] = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    query = db.query(Shipment)
    if risk_level:
        query = query.filter(Shipment.risk_level == risk_level)
    if shipping_mode:
        query = query.filter(Shipment.shipping_mode == shipping_mode)
    
    total = query.count()
    shipments = query.order_by(Shipment.predicted_delay_probability.desc()).offset(offset).limit(limit).all()
    
    # If DB empty, fallback to rich sample list
    if total == 0:
        samples = get_sample_manifest()
        return {"total": len(samples), "items": samples[:limit]}
        
    return {"total": total, "items": shipments}

@router.post("/predict", response_model=ShipmentPredictionResponse)
def predict_shipment_disruption(payload: ShipmentPredictionRequest, db: Session = Depends(get_db)):
    try:
        data = payload.model_dump()
        result = disruption_service.predict(data)
        
        # Optionally persist new prediction record
        try:
            shipment_rec = Shipment(
                tracking_no=f"SHP-{payload.shipping_mode[:3].upper()}-{abs(hash(str(data))) % 8999 + 1000}",
                origin="Global Hub",
                destination=payload.order_region,
                shipping_mode=payload.shipping_mode,
                order_region=payload.order_region,
                customer_country=payload.customer_country,
                product_category=payload.product_category,
                order_item_quantity=payload.order_item_quantity,
                product_price=payload.product_price,
                order_profit_ratio=payload.order_profit_ratio,
                distance_km=payload.distance_km,
                weather_hazard_index=payload.weather_hazard_index,
                port_congestion_level=payload.port_congestion_level,
                predicted_delay_probability=result["risk_probability"],
                predicted_delay_days=result.get("predicted_delay_days", 0.0),
                risk_level="High" if result["risk_probability"] >= 0.55 else ("Medium" if result["risk_probability"] >= 0.35 else "Low"),
                is_disrupted=result["late_delivery_risk"]
            )
            db.add(shipment_rec)
            db.commit()
        except Exception:
            db.rollback()
            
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
            "port_congestion_level": "High",
            "predicted_delay_probability": 0.78,
            "risk_level": "High"
        },
        {
            "tracking_no": "SHP-2026-9042",
            "origin": "DE-HAM (Hamburg)",
            "destination": "NL-RTM (Rotterdam)",
            "shipping_mode": "Second Class",
            "order_region": "Western Europe",
            "customer_country": "Netherlands",
            "product_category": "Industrial Machinery",
            "order_item_quantity": 1,
            "product_price": 3200.00,
            "order_profit_ratio": 0.15,
            "distance_km": 480.0,
            "weather_hazard_index": 2.1,
            "port_congestion_level": "Low",
            "predicted_delay_probability": 0.18,
            "risk_level": "Low"
        },
        {
            "tracking_no": "SHP-2026-3190",
            "origin": "SG-SIN (Singapore)",
            "destination": "AE-DXB (Dubai)",
            "shipping_mode": "First Class",
            "order_region": "Middle East",
            "customer_country": "United Arab Emirates",
            "product_category": "Consumer Electronics",
            "order_item_quantity": 8,
            "product_price": 185.00,
            "order_profit_ratio": 0.31,
            "distance_km": 5820.0,
            "weather_hazard_index": 4.2,
            "port_congestion_level": "Medium",
            "predicted_delay_probability": 0.44,
            "risk_level": "Medium"
        }
    ]
