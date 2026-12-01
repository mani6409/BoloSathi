from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database.connection import SessionLocal
from ..schemas.chat import ChatRequest, ChatResponse
from ..services.intent_handler import detect_intent
from ..services.scheme_retriever import retrieve_schemes
from ..services.response_builder import build_response
from ..services.conversation_manager import get_context, set_context
from ..database import models

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat_endpoint(request: ChatRequest, db: Session = Depends(get_db)):
    # Basic validation
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # Detect intent
    intent = detect_intent(request.message)

    # Retrieve schemes based on message keywords (simple fallback to full list if intent is generic)
    schemes = []
    if intent in ["scheme_search", "scheme_info", "benefits", "eligibility", "documents", "application"]:
        schemes = retrieve_schemes(request.message, db)

    # Conversation context handling (store last accessed scheme ids for follow‑ups)
    if schemes:
        # For simplicity store the first matched scheme id as context
        set_context(request.conversation_id, schemes[0].id)
    else:
        # If no new scheme, try to retrieve previous context
        ctx_id = get_context(request.conversation_id)
        if ctx_id:
            scheme = db.query(models.Scheme).filter(models.Scheme.id == ctx_id).first()
            if scheme:
                schemes = [scheme]

    # Build response
    reply, needs_clarification, scheme_ids, source_urls = build_response(
        intent=intent,
        schemes=schemes,
        language=request.language,
        original_message=request.message,
    )

    return ChatResponse(
        reply=reply,
        language=request.language,
        intent=intent,
        schemes=scheme_ids,
        needs_clarification=needs_clarification,
        source_urls=source_urls,
    )
