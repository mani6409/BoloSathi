from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date

class SchemeBase(BaseModel):
    scheme_id: str = Field(..., description="Unique identifier")
    scheme_name: str
    scheme_name_hi: Optional[str] = None
    scheme_level: str                     # Central / State / UT
    state: Optional[str] = None           # State name or ALL_INDIA
    department: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    benefits: Optional[str] = None
    eligibility: Optional[str] = None
    documents: Optional[str] = None
    application_process: Optional[str] = None
    application_url: Optional[str] = None
    official_source_url: Optional[str] = None
    status: Optional[str] = None          # Active / Closed / Discontinued / Unverified
    last_verified: Optional[date] = None
    source_language: Optional[str] = None

    # Legacy fields – kept for compatibility
    keywords: Optional[str] = None
    description_hi: Optional[str] = None
    description_en: Optional[str] = None
    source_url: Optional[str] = None      # alias of official_source_url

    class Config:
        orm_mode = True

# API response model – includes DB primary key
class SchemeOut(SchemeBase):
    id: int
