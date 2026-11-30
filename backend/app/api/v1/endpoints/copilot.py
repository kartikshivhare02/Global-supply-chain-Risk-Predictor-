from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from backend.app.schemas.copilot import (
    CopilotQueryRequest,
    CopilotQueryResponse
)
from backend.app.rag.copilot_service import copilot_service
from backend.app.db.database import get_db
from backend.app.db.models import CopilotChatLog

router = APIRouter(prefix="/copilot", tags=["AI Supply Chain Copilot & RAG"])

@router.post("/chat", response_model=CopilotQueryResponse)
def query_copilot(payload: CopilotQueryRequest, db: Session = Depends(get_db)):
    try:
        response = copilot_service.answer_query(payload.query)
        
        # Persist conversation log to DB
        try:
            log_entry = CopilotChatLog(
                session_id=payload.session_id or "default-session",
                user_query=payload.query,
                bot_response=response["answer"],
                citations_json=response.get("citations", [])
            )
            db.add(log_entry)
            db.commit()
        except Exception:
            db.rollback()

        return {
            "query": payload.query,
            "answer": response["answer"],
            "citations": response.get("citations", []),
            "recommended_actions": response.get("recommended_actions", []),
            "confidence_score": 0.94
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
