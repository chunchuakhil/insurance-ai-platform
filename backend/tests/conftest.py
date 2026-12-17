import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.config import settings
from app.core.dependencies import get_db

test_engine = create_engine(settings.test_database_url, pool_pre_ping=True)

TestingSessionLocal = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)


@pytest.fixture
def client():
    connection = test_engine.connect()
    transaction = connection.begin()

    previous_override = app.dependency_overrides.get(get_db)

    def override_get_db():
        db = TestingSessionLocal(bind=connection)
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app, raise_server_exceptions=False) as test_client:
            yield test_client
    finally:
        if previous_override is None:
            app.dependency_overrides.pop(get_db, None)
        else:
            app.dependency_overrides[get_db] = previous_override

        transaction.rollback()
        connection.close()
