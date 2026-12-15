from app.services.agent_service import run_agent
from app.database.connection import SessionLocal


def get_agent_service():
    return run_agent


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
