from typing import List
from sqlalchemy.orm import Session
from ..database import models
from .intent_handler import search_schemes


def retrieve_schemes(query: str, db: Session) -> List[models.Scheme]:
    # Use the simple search from intent_handler
    return search_schemes(query, db)
