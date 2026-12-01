from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    language: str
    conversation_id: str
    context_scheme_id: Optional[int] = None

class ChatResponse(BaseModel):
    reply: str
    language: str
    intent: str
    schemes: Optional[list[int]] = None
    needs_clarification: bool = False
    source_urls: Optional[list[str]] = None
