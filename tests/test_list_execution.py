class TestRunForCounts:
    """POST /list/{listId}/count"""

    def test_status_200(self, client, list_id):
        payload = {"TypeOfCount": "EMAIL", "DedupeType": "EMAIL"}
        response = client.post(f"/list/{list_id}/count", json=payload)
        assert response.status_code == 200

    def test_returns_count_object(self, client, list_id):
        payload = {"TypeOfCount": "EMAIL", "DedupeType": "EMAIL"}
        response = client.post(f"/list/{list_id}/count", json=payload)
        data = response.json()
        for field in ["PersonnelCount", "InstitutionCount"]:
            assert field in data, f"Missing field: {field}"

    def test_counts_are_non_negative(self, client, list_id):
        payload = {"TypeOfCount": "EMAIL", "DedupeType": "EMAIL"}
        response = client.post(f"/list/{list_id}/count", json=payload)
        data = response.json()
        assert data["PersonnelCount"] >= 0
        assert data["InstitutionCount"] >= 0


class TestRunForOutputSync:
    """GET /list/{listId}/output/sync"""
    # not yet implemented output/sync -> syncasync
    def test_status_500(self, client, list_id):
        response = client.get(f"/list/{list_id}/output/sync")
        assert response.status_code == 500


class TestRunForOutputStream:
    """GET /list/{listId}/output/stream"""

    def test_status_200(self, client, list_id):
        response = client.get(f"/list/{list_id}/output/stream")
        assert response.status_code == 200
