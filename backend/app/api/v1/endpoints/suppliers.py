import uuid
from fastapi import APIRouter, HTTPException
from backend.app.schemas.suppliers import (
    SupplierRiskEvaluationRequest,
    SupplierRiskResponse,
    SupplierDependencyGraphResponse
)
from backend.app.ml_engine.supplier_scorer import supplier_scorer

router = APIRouter(prefix="/suppliers", tags=["Supplier Risk Intelligence"])

@router.post("/evaluate", response_model=SupplierRiskResponse)
def evaluate_supplier(payload: SupplierRiskEvaluationRequest):
    try:
        eval_result = supplier_scorer.evaluate(
            otif_compliance_pct=payload.otif_compliance_pct,
            defect_rate_ppm=payload.defect_rate_ppm,
            financial_health_score=payload.financial_health_score,
            lead_time_days=payload.lead_time_days,
            lead_time_variance=payload.lead_time_variance,
            single_source_criticality=payload.single_source_criticality
        )
        return {
            "supplier_id": str(uuid.uuid4())[:8],
            "supplier_name": payload.supplier_name,
            **eval_result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/list")
def list_benchmark_suppliers():
    suppliers_raw = [
        {"name": "Taiwan Micro-Silicon Fab", "country": "Taiwan", "tier": "Tier 1", "otif": 91.2, "ppm": 120, "fin": 88.0, "lt": 45, "lt_var": 3.0, "single": True},
        {"name": "Rhine Precision Gears GmbH", "country": "Germany", "tier": "Tier 1", "otif": 96.5, "ppm": 45, "fin": 92.0, "lt": 18, "lt_var": 1.2, "single": False},
        {"name": "Nippon Advanced Polymers", "country": "Japan", "tier": "Tier 2", "otif": 84.0, "ppm": 850, "fin": 62.0, "lt": 35, "lt_var": 8.5, "single": False},
        {"name": "Shanghai Dynamic Battery Ltd", "country": "China", "tier": "Tier 1", "otif": 78.5, "ppm": 1400, "fin": 48.0, "lt": 40, "lt_var": 9.2, "single": True},
        {"name": "Rotterdam Logistics & Cold Chain", "country": "Netherlands", "tier": "Tier 2", "otif": 94.0, "ppm": 60, "fin": 82.0, "lt": 10, "lt_var": 2.0, "single": False}
    ]
    
    results = []
    for s in suppliers_raw:
        res = supplier_scorer.evaluate(
            otif_compliance_pct=s["otif"],
            defect_rate_ppm=s["ppm"],
            financial_health_score=s["fin"],
            lead_time_days=s["lt"],
            lead_time_variance=s["lt_var"],
            single_source_criticality=s["single"]
        )
        results.append({
            "id": f"SUP-{s['name'][:3].upper()}",
            "name": s["name"],
            "country": s["country"],
            "tier": s["tier"],
            "otif_compliance": s["otif"],
            "defect_ppm": s["ppm"],
            "financial_score": s["fin"],
            "lead_time_days": s["lt"],
            "single_source": s["single"],
            **res
        })
    return results

@router.get("/graph", response_model=SupplierDependencyGraphResponse)
def get_supplier_dependency_graph():
    nodes = [
        {"id": "SUP-TSMC", "name": "Taiwan Micro-Silicon Fab", "country": "Taiwan", "tier": "Tier 1", "risk_score": 68.4, "risk_category": "High"},
        {"id": "SUP-RHINE", "name": "Rhine Precision Gears", "country": "Germany", "tier": "Tier 1", "risk_score": 18.2, "risk_category": "Low"},
        {"id": "SUP-NIPPON", "name": "Nippon Advanced Polymers", "country": "Japan", "tier": "Tier 2", "risk_score": 52.1, "risk_category": "Medium"},
        {"id": "SUP-SHANGHAI", "name": "Shanghai Dynamic Battery", "country": "China", "tier": "Tier 1", "risk_score": 79.5, "risk_category": "Critical"},
        {"id": "HUB-ROTTERDAM", "name": "Rotterdam Global Distribution Hub", "country": "Netherlands", "tier": "Hub", "risk_score": 38.0, "risk_category": "Medium"},
        {"id": "PLANT-MUNICH", "name": "Munich Central Assembly Plant", "country": "Germany", "tier": "OEM Facility", "risk_score": 12.0, "risk_category": "Low"}
    ]
    
    edges = [
        {"source": "SUP-NIPPON", "target": "SUP-TSMC", "dependency_level": "Critical Raw Material", "annual_spend_usd": 14200000},
        {"source": "SUP-TSMC", "target": "HUB-ROTTERDAM", "dependency_level": "Finished Microchips", "annual_spend_usd": 58000000},
        {"source": "SUP-RHINE", "target": "PLANT-MUNICH", "dependency_level": "Direct Subassembly", "annual_spend_usd": 22000000},
        {"source": "SUP-SHANGHAI", "target": "HUB-ROTTERDAM", "dependency_level": "Battery Packs", "annual_spend_usd": 39000000},
        {"source": "HUB-ROTTERDAM", "target": "PLANT-MUNICH", "dependency_level": "Consolidated JIT Freight", "annual_spend_usd": 97000000}
    ]
    
    return {
        "nodes": nodes,
        "edges": edges,
        "bottleneck_suppliers": ["Taiwan Micro-Silicon Fab", "Shanghai Dynamic Battery Ltd"],
        "systemic_risk_index": 54.8
    }

