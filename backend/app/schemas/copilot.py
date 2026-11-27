from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class CopilotQueryRequest(BaseModel):
    query: str = Field(..., example="What are the top 3 high-risk shipments arriving in Rotterdam this week?")
    session_id: Optional[str] = "default-session"
    include_mitigation_plan: bool = True

class DocumentCitation(BaseModel):
    source_title: str
    section: str
    relevance_score: float
    snippet: str

class CopilotQueryResponse(BaseModel):
    query: str
    answer: str
    citations: List[DocumentCitation]
    recommended_actions: List[str]
    confidence_score: float

