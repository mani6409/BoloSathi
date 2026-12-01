import json
from pathlib import Path
from sqlalchemy.orm import Session
from .connection import Base
from .models import Scheme
from datetime import datetime


# Path to the JSON data file (relative to this script's location)
DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "schemes.json"

def seed_schemes(db: Session):
    """Insert scheme records into the database if not already present.
    The function is idempotent – it will skip any scheme whose `name` already exists.
    """
    if not DATA_PATH.is_file():
        raise FileNotFoundError(f"Scheme data file not found: {DATA_PATH}")

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        schemes = json.load(f)

    for item in schemes:
        # Simple upsert based on name
        existing = db.query(Scheme).filter(Scheme.name == item["name"]).first()
        if existing:
            continue
        scheme = Scheme(
            name=item.get("name"),
            category=item.get("category"),
            description=item.get("description"),
            benefits=item.get("benefits"),
            eligibility=item.get("eligibility"),
            documents=item.get("documents"),
            application=item.get("application"),
            keywords=",".join(item.get("keywords", [])),
            description_hi=item.get("description_hi"),
            description_en=item.get("description_en"),
            source_url=item.get("source_url"),
            # Convert string date to Python date object if needed
            raw_date = item.get("last_verified")
            if isinstance(raw_date, str):
                try:
                    parsed_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
                except Exception:
                    parsed_date = None
            else:
                parsed_date = raw_date

        )
        db.add(scheme)
    db.commit()


def seed_national_schemes(db: Session):
    """
    Insert the 38 verified central‑government farmer schemes.
    Idempotent – skips a scheme if `scheme_id` already exists.
    """
    import json
    from pathlib import Path

    data_path = Path(__file__).resolve().parent.parent.parent / "data" / "national_schemes.json"
    if not data_path.is_file():
        raise FileNotFoundError(f"National scheme data file not found: {data_path}")

    with open(data_path, "r", encoding="utf-8") as f:
        schemes = json.load(f)

    for item in schemes:
        exists = db.query(Scheme).filter(Scheme.scheme_id == item["scheme_id"]).first()
        if exists:
            continue
        scheme = Scheme(
            scheme_id=item["scheme_id"],
            scheme_name=item["scheme_name"],
            scheme_name_hi=item.get("scheme_name_hi"),
            scheme_level=item["scheme_level"],
            state=item["state"],
            department=item.get("department"),
            category=item.get("category"),
            description=item.get("description"),
            benefits=item.get("benefits"),
            eligibility=item.get("eligibility"),
            documents=item.get("documents"),
            application_process=item.get("application_process"),
            application_url=item.get("application_url"),
            official_source_url=item.get("official_source_url"),
            status=item.get("status"),
            last_verified=item.get("last_verified"),
            source_language=item.get("source_language"),
            # Legacy fields for compatibility
            keywords=item.get("keywords"),
            description_hi=item.get("description_hi"),
            description_en=item.get("description_en"),
            # source_url column no longer exists; omit it
        )
        db.add(scheme)
    db.commit()
