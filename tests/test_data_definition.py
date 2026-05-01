class TestDataDefinitionActive:
    """GET /data-definition/active"""

    def test_status_200(self, client):
        response = client.get("/data-definition/active")
        assert response.status_code == 200

    def test_returns_list(self, client):
        response = client.get("/data-definition/active")
        assert isinstance(response.json(), list)

    def test_contains_records(self, client):
        response = client.get("/data-definition/active")
        assert len(response.json()) > 0, "Expected at least one active data definition"

    def test_records_have_id_field(self, client):
        response = client.get("/data-definition/active")
        first = response.json()[0]
        assert "FieldId" in first


class TestDataDefinitionCategories:
    """GET /data-definition/active/categories"""

    def test_status_200(self, client):
        response = client.get("/data-definition/active/categories")
        assert response.status_code == 200

    def test_returns_list(self, client):
        response = client.get("/data-definition/active/categories")
        assert isinstance(response.json(), list)

    def test_contains_categories(self, client):
        response = client.get("/data-definition/active/categories")
        assert len(response.json()) > 0, "Expected at least one category"
