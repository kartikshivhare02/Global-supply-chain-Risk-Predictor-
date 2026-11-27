from fastapi import APIRouter, HTTPException
from backend.app.schemas.copilot import (
    CopilotQueryRequest,
    CopilotQueryResponse
)
from backend.app.rag.copilot_service import copilot_service

router = APIRouter(prefix="/copilot", tags=["AI Supply Chain Copilot & RAG"])

@router.post("/chat", response_model=CopilotQueryResponse)
def query_copilot(payload: CopilotQueryRequest):
    try:
        response = copilot_service.answer_query(payload.query)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

