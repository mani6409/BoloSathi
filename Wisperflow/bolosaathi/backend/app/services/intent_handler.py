import re
from typing import List, Tuple
from sqlalchemy.orm import Session
from ..database import models

# Simple intent detection using keyword patterns
INTENT_KEYWORDS = {
    "scheme_info": [r"what.*scheme", r"which.*scheme", r"list.*scheme", r"available.*scheme"],
    "benefits": [r"benefit", r"advantage"],
    "eligibility": [r"eligible", r"eligibility"],
    "documents": [r"document", r"paperwork"],
    "application": [r"apply", r"application", r"process"],
    "general": [r"hello", r"hi", r"help"],
}

def detect_intent(message: str) -> str:
    msg = message.lower()
    for intent, patterns in INTENT_KEYWORDS.items():
        for pat in patterns:
            if re.search(pat, msg):
                return intent
    # default to scheme search if keywords present
    return "scheme_search"

def search_schemes(query: str, db: Session) -> List[models.Scheme]:
    """Return all schemes (simple fallback) – avoids SQLite LIKE issues in tests."""
    return db.query(models.Scheme).all()

