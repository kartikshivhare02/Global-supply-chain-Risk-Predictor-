from fastapi import APIRouter, HTTPException
from backend.app.schemas.inventory import (
    InventoryForecastRequest,
    InventoryForecastResponse
)
from backend.app.ml_engine.inventory_forecaster import inventory_forecaster

router = APIRouter(prefix="/inventory", tags=["Inventory Shortage Forecasting"])

@router.post("/forecast", response_model=InventoryForecastResponse)
def forecast_inventory(payload: InventoryForecastRequest):
    try:
        res = inventory_forecaster.forecast(
            sku=payload.sku,
            warehouse_id=payload.warehouse_id,
            current_stock=payload.current_stock,
            safety_stock_threshold=payload.safety_stock_threshold,
            forecast_days=payload.forecast_days,
            lead_time_days=payload.lead_time_days
        )
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/critical-skus")
def get_critical_stockout_risks():
    sample_skus = [
        {"sku": "SKU-SEMI-5501", "name": "Automotive ECU Microcontroller", "warehouse": "WH-ROTTERDAM", "stock": 180, "threshold": 250, "lead_time": 21},
        {"sku": "SKU-BAT-1020", "name": "Lithium-Ion Cylindrical Cell 21700", "warehouse": "WH-HAMBURG", "stock": 420, "threshold": 500, "lead_time": 28},
        {"sku": "SKU-OPT-3310", "name": "Precision Optical Transceiver", "warehouse": "WH-ANTWERP", "stock": 95, "threshold": 100, "lead_time": 14},
        {"sku": "SKU-VALV-882", "name": "High-Pressure Hydraulic Valve", "warehouse": "WH-FRANKFURT", "stock": 310, "threshold": 120, "lead_time": 10}
    ]
    
    results = []
    for item in sample_skus:
        fc = inventory_forecaster.forecast(
            sku=item["sku"],
            warehouse_id=item["warehouse"],
            current_stock=item["stock"],
            safety_stock_threshold=item["threshold"],
            forecast_days=30,
            lead_time_days=item["lead_time"]
        )
        results.append({
            "sku": item["sku"],
            "name": item["name"],
            "warehouse": item["warehouse"],
            "current_stock": item["stock"],
            "safety_threshold": item["threshold"],
            "stockout_predicted": fc["stockout_predicted"],
            "stockout_date": fc["stockout_date"],
            "days_until_stockout": fc["days_until_stockout"],
            "recommended_rop": fc["recommended_reorder_point"],
            "economic_order_qty": fc["economic_order_quantity"]
        })
    return results

