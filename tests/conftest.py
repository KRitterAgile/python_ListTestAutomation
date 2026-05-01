import pytest
from api.client import ListEngineClient

CREATE_LIST_PAYLOAD = {
    "UserId": 59248,
    "Name": "ListEngine QA Automated Test",
    "Description": "Created by pytest E2E suite",
}


@pytest.fixture(scope="session")
def client() -> ListEngineClient:
    """Single HTTP client shared across the entire test session."""
    return ListEngineClient()


@pytest.fixture(scope="session")
def created_list(client) -> dict:
    """
    Creates a list once for the session and yields its response body.
    No teardown yet — no confirmed DELETE /list endpoint in the collection.
    Add a client.delete() call here when that endpoint is available.
    """
    response = client.post("/list", json=CREATE_LIST_PAYLOAD)
    assert response.status_code == 200, f"List creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def list_id(created_list) -> int:
    """Convenience fixture — the integer ID of the session's test list."""
    return created_list["Id"]
