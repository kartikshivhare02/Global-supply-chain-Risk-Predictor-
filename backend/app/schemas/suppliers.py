from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class SupplierRiskEvaluationRequest(BaseModel):
    supplier_name: str
    country: str
    tier: str = Field("Tier 1", example="Tier 1")
    otif_compliance_pct: float = Field(..., ge=0.0, le=100.0, example=92.5)  # On-Time In-Full
    defect_rate_ppm: float = Field(..., ge=0.0, example=450.0)             # Parts Per Million
    financial_health_score: float = Field(..., ge=0.0, le=100.0, example=78.0) # Altman-derived
    lead_time_days: float = Field(..., ge=1.0, example=24.0)
    lead_time_variance: float = Field(..., ge=0.0, example=3.2)
    esg_compliance_score: float = Field(85.0, ge=0.0, le=100.0)
    single_source_criticality: bool = Field(False)

class SupplierRiskResponse(BaseModel):
    supplier_id: str
    supplier_name: str
    composite_risk_score: float  # 0 to 100 (higher = riskier)
    risk_category: str           # Low, Medium, High, Critical
    ahp_component_weights: Dict[str, float]
    dimension_scores: Dict[str, float]
    mitigation_advice: List[str]

class SupplierNode(BaseModel):
    id: str
    name: str
    country: str
    tier: str
    risk_score: float
    risk_category: str

class SupplierEdge(BaseModel):
    source: str
    target: str
    dependency_level: str
    annual_spend_usd: float

class SupplierDependencyGraphResponse(BaseModel):
    nodes: List[SupplierNode]
    edges: List[SupplierEdge]
    bottleneck_suppliers: List[str]
    systemic_risk_index: float

