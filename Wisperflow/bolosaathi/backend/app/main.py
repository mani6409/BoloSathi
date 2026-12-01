from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import health, schemes, chat

app = FastAPI(title="BoloSaathi Backend")

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(schemes.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

# Create tables on startup
@app.on_event("startup")
async def startup_event():
    # Import here to avoid circular imports
    from .database.connection import engine, Base
    from .database import models
    # Create tables
    Base.metadata.create_all(bind=engine)
    # Seed data if empty
    from .database.seed import seed_schemes
    from .database.connection import SessionLocal
    db = SessionLocal()
    try:
        if db.query(models.Scheme).first() is None:
            seed_schemes(db)
    finally:
        db.close()

