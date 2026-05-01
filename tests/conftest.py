import pytest
from api.client import ListEngineClient

CREATE_LIST_PAYLOAD = {
    "UserId": 59248,
    "Name": "ListEngine QA Automated Test",
    "Description": "Created by pytest E2E suite",
    "Layout": "2042"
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


UPDATE_LIST_NAME = "ListEngine QA Automated Test - Updated"
UPDATE_LIST_DESCRIPTION = "Updated by pytest E2E suite"
UPDATE_LIST_USER_ID = 59248
UPDATE_LIST_CLIENT_ID = 3


@pytest.fixture(scope="session")
def updated_list(client, list_id) -> dict:
    """
    Updates the session list once and yields the response body.
    Runs lazily — only when TestListUpdate tests request it, after Get tests have run.
    """
    payload = {
        "Id": list_id,
        "Status": "DEFINING",
        "Name": UPDATE_LIST_NAME,
        "Description": UPDATE_LIST_DESCRIPTION,
        "UserId": UPDATE_LIST_USER_ID,
        "ClientId": UPDATE_LIST_CLIENT_ID,
        "ListCountConfiguration": {"TypeOfCount": "BOTH", "DedupeType": "PERS"},
        "PricingModel": "STANDARD",
        "Layout": "2042",
    }
    response = client.put("/list", json=payload)
    assert response.status_code == 200, f"List update failed: {response.text}"
    yield response.json()
