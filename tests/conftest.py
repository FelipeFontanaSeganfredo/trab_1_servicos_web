import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.Database import Base, engine

@pytest.fixture(scope="function", autouse=True)
def setup_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)