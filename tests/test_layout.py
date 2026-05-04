KNOWN_LAYOUT_ID = 2042
LAYOUT_CATEGORY = "Public"


class TestLayoutGetById:
    """GET /layout/{id}"""

    def test_status_200(self, client):
        response = client.get(f"/layout/{KNOWN_LAYOUT_ID}")
        assert response.status_code == 200

    def test_returns_object(self, client):
        response = client.get(f"/layout/{KNOWN_LAYOUT_ID}")
        assert isinstance(response.json(), dict)

    def test_id_matches(self, client):
        response = client.get(f"/layout/{KNOWN_LAYOUT_ID}")
        assert response.json()["Id"] == KNOWN_LAYOUT_ID

    def test_has_required_fields(self, client):
        response = client.get(f"/layout/{KNOWN_LAYOUT_ID}")
        data = response.json()
        for field in ["Id", "Name"]:
            assert field in data, f"Missing field: {field}"


class TestLayoutsGetByCategory:
    """GET /layouts?category=Public"""

    def test_status_200(self, client):
        response = client.get("/layouts", params={"category": LAYOUT_CATEGORY})
        assert response.status_code == 200

    def test_returns_list(self, client):
        response = client.get("/layouts", params={"category": LAYOUT_CATEGORY})
        assert isinstance(response.json(), list)

    def test_contains_layouts(self, client):
        response = client.get("/layouts", params={"category": LAYOUT_CATEGORY})
        assert len(response.json()) > 0, "Expected at least one layout"

    def test_known_layout_in_results(self, client):
        response = client.get("/layouts", params={"category": LAYOUT_CATEGORY})
        ids = [item["Id"] for item in response.json()]
        assert KNOWN_LAYOUT_ID in ids, f"Layout {KNOWN_LAYOUT_ID} not found in results"
