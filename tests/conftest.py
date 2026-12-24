import os
os.environ["SECRET_KEY"] = "test-secret-key"
from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import sessionmaker
from database import Base, SessionLocal
from database import get_db
from main import app
from sqlalchemy import create_engine

URL = "sqlite:///./test.db"
engine = create_engine(URL, connect_args={"check_same_thread": False})
TestSessionLocal = sessionmaker(autoflush=False,bind=engine)
def get_testdb():
    testdb = TestSessionLocal()
    try:
        yield testdb
    finally:
        testdb.close()

app.dependency_overrides[get_db] = get_testdb

@pytest.fixture(autouse=True)
def reset_state():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)

