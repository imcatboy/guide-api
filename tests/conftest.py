import pytest

from fastapi.testclient import TestClient

from app.dependencies.auth import verify_token
from app.main import app


@pytest.fixture(scope="session")
def auth_headers():
    return {"Authorization": "Bearer test-token"}


@pytest.fixture(scope="session")
def client():
    async def _fake_verify_token():
        return "test-token"

    app.dependency_overrides[verify_token] = _fake_verify_token

    with TestClient(app) as c:
        yield c
    
    app.dependency_overrides.clear()