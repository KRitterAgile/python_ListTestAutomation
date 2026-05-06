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
        "ListCountConfigurationDTO": {"TypeOfCount": "BOTH", "DedupeType": "PERS"},
        "PricingModel": "STANDARD",
        "Layout": "2042"
    }
    response = client.put("/list", json=payload)
    assert response.status_code == 200, f"List update failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_1(client, list_id) -> dict:
    response = client.post(f"/list/{list_id}/segment", json={"ListId": list_id, "Name": "Buildings"})
    assert response.status_code == 200, f"Segment 1 creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_1_id(segment_1) -> int:
    return segment_1["Id"]


@pytest.fixture(scope="session")
def segment_2(client, list_id) -> dict:
    response = client.post(f"/list/{list_id}/segment", json={"ListId": list_id, "Name": "Segment 2"})
    assert response.status_code == 200, f"Segment 2 creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_2_id(segment_2) -> int:
    return segment_2["Id"]


@pytest.fixture(scope="session")
def segment_detail_discrete(client, segment_1_id) -> dict:
    payload = {
        "SegmentId": segment_1_id,
        "Id": 0,
        "SegmentType": "DISCRETE",
        "SegmentSubType": "PERSONNEL",
        "Values": ["16", "18"],
        "DataDefinitionDTO": {"FieldId": 75},
        "Restriction": "Include",
        "Status": "ACTIVE"
    }
    response = client.post(f"/segment/{segment_1_id}/segment-detail", json=payload)
    assert response.status_code == 200, f"Discrete segment detail creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_detail_discrete_id(segment_detail_discrete) -> int:
    return segment_detail_discrete["Id"]


@pytest.fixture(scope="session")
def segment_detail_range(client, segment_2_id) -> dict:
    payload = {
        "SegmentId": segment_2_id,
        "Id": 0,
        "SegmentType": "RANGE",
        "LowValue": "30000",
        "HighValue": "60000",
        "DataDefinitionDTO": {"FieldId": 193},
        "Restriction": "Include",
        "Status": "ACTIVE"
    }
    response = client.post(f"/segment/{segment_2_id}/segment-detail", json=payload)
    assert response.status_code == 200, f"Range segment detail creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_detail_range_id(segment_detail_range) -> int:
    return segment_detail_range["Id"]


@pytest.fixture(scope="session")
def segment_detail_zip_radius(client, segment_2_id) -> dict:
    payload = {
        "SegmentId": segment_2_id,
        "Id": 0,
        "SegmentType": "ZIPRADIUS",
        "ZipCode": "54703",
        "Radius": "50",
        "DataDefinitionDTO": {"FieldId": 204},
        "Restriction": "Include",
        "Status": "ACTIVE"
    }
    response = client.post(f"/segment/{segment_2_id}/segment-detail", json=payload)
    assert response.status_code == 200, f"Zip radius segment detail creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def segment_detail_zip_radius_id(segment_detail_zip_radius) -> int:
    return segment_detail_zip_radius["Id"]


@pytest.fixture(scope="session")
def output_field(client, list_id) -> dict:
    response = client.post(f"/list/{list_id}/output-field", json={"fieldId": 75})
    assert response.status_code == 200, f"Output field creation failed: {response.text}"
    yield response.json()


@pytest.fixture(scope="session")
def output_field_id(output_field) -> int:
    return output_field["Id"]
