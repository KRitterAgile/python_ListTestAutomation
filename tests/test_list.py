from tests.conftest import UPDATE_LIST_NAME

USER_ID = 59248
CLIENT_ID = 3


class TestListCreate:
    """POST /list — shape assertions on the session fixture response."""

    def test_response_has_id(self, created_list):
        assert "Id" in created_list

    def test_response_has_name(self, created_list):
        assert "Name" in created_list

    def test_name_matches_payload(self, created_list):
        assert created_list["Name"] == "ListEngine QA Automated Test"


class TestListGetById:
    """GET /list/{list_id}"""

    def test_status_200(self, client, list_id):
        response = client.get(f"/list/{list_id}")
        assert response.status_code == 200

    def test_returns_object(self, client, list_id):
        response = client.get(f"/list/{list_id}")
        assert isinstance(response.json(), dict)

    def test_id_matches(self, client, list_id):
        response = client.get(f"/list/{list_id}")
        assert response.json()["Id"] == list_id

    def test_has_required_fields(self, client, list_id):
        response = client.get(f"/list/{list_id}")
        data = response.json()
        for field in ["Id", "Name", "Description", "UserId"]:
            assert field in data, f"Missing field: {field}"


class TestListsGetByFilters:
    """GET /lists?userId=&clientId=&offset=&limit="""

    def test_status_200(self, client):
        response = client.get("/lists", params={"userId": USER_ID, "clientId": CLIENT_ID, "offset": 0, "limit": 1000})
        assert response.status_code == 200

    def test_returns_paginated_wrapper(self, client):
        response = client.get("/lists", params={"userId": USER_ID, "clientId": CLIENT_ID, "offset": 0, "limit": 1000})
        data = response.json()
        for field in ["lists", "total", "offset", "limit"]:
            assert field in data, f"Missing pagination field: {field}"

    def test_returns_list(self, client):
        response = client.get("/lists", params={"userId": USER_ID, "clientId": CLIENT_ID, "offset": 0, "limit": 1000})
        assert isinstance(response.json()["lists"], list)

    def test_created_list_in_results(self, client, list_id):
        response = client.get("/lists", params={"userId": USER_ID, "clientId": CLIENT_ID, "offset": 0, "limit": 1000})
        ids = [item["Id"] for item in response.json()["lists"]]
        assert list_id in ids, f"Created list {list_id} not found in filtered results"


class TestListUpdate:
    """PUT /list — shape and value assertions on the session fixture response."""

    def test_response_has_id(self, updated_list):
        assert "Id" in updated_list

    def test_name_reflects_update(self, updated_list):
        assert updated_list["Name"] == UPDATE_LIST_NAME

    def test_get_reflects_update(self, client, list_id):
        response = client.get(f"/list/{list_id}")
        assert response.json()["Name"] == UPDATE_LIST_NAME
