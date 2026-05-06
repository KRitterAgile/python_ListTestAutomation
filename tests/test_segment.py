class TestSegmentCreate:
    """POST /list/{listId}/segment — shape assertions on the session fixture response."""

    def test_response_has_id(self, segment_1):
        assert "Id" in segment_1

    def test_response_has_name(self, segment_1):
        assert "Name" in segment_1

    def test_name_matches_payload(self, segment_1):
        assert segment_1["Name"] == "Buildings"


class TestSegmentGetById:
    """GET /list/{listId}/segment/{id}"""

    def test_status_200(self, client, list_id, segment_1_id):
        response = client.get(f"/list/{list_id}/segment/{segment_1_id}")
        assert response.status_code == 200

    def test_returns_object(self, client, list_id, segment_1_id):
        response = client.get(f"/list/{list_id}/segment/{segment_1_id}")
        assert isinstance(response.json(), dict)

    def test_id_matches(self, client, list_id, segment_1_id):
        response = client.get(f"/list/{list_id}/segment/{segment_1_id}")
        assert response.json()["Id"] == segment_1_id

    def test_has_required_fields(self, client, list_id, segment_1_id):
        response = client.get(f"/list/{list_id}/segment/{segment_1_id}")
        data = response.json()
        for field in ["Id", "Name"]:
            assert field in data, f"Missing field: {field}"


class TestSegmentUpdate:
    """PUT /list/{listId}/segment"""

    def test_status_200(self, client, list_id, segment_2_id):
        payload = {"Id": segment_2_id, "Name": "Seg 2 UPDATED SEG"}
        response = client.put(f"/list/{list_id}/segment", json=payload)
        assert response.status_code == 200

    def test_name_reflects_update(self, client, list_id, segment_2_id):
        payload = {"Id": segment_2_id, "Name": "Seg 2 UPDATED SEG"}
        client.put(f"/list/{list_id}/segment", json=payload)
        response = client.get(f"/list/{list_id}/segment/{segment_2_id}")
        assert response.json()["Name"] == "Seg 2 UPDATED SEG"


class TestSegmentsResort:
    """PUT /list/{listId}/segments/resort"""

    def test_status_200(self, client, list_id, segment_1_id, segment_2_id):
        payload = {"SegmentIds": [segment_2_id, segment_1_id]}
        response = client.put(f"/list/{list_id}/segments/resort", json=payload)
        assert response.status_code == 200

    def test_returns_list(self, client, list_id, segment_1_id, segment_2_id):
        payload = {"SegmentIds": [segment_2_id, segment_1_id]}
        response = client.put(f"/list/{list_id}/segments/resort", json=payload)
        assert isinstance(response.json(), list)

    def test_order_reflects_resort(self, client, list_id, segment_1_id, segment_2_id):
        payload = {"SegmentIds": [segment_2_id, segment_1_id]}
        response = client.put(f"/list/{list_id}/segments/resort", json=payload)
        returned_ids = [seg["Id"] for seg in response.json()]
        assert returned_ids == [segment_2_id, segment_1_id]


class TestSegmentCopy:
    """POST /list/{listId}/segment/{id}/copy"""

    def test_status_200(self, client, list_id, segment_1_id):
        response = client.post(f"/list/{list_id}/segment/{segment_1_id}/copy")
        assert response.status_code == 200

    def test_returns_new_segment(self, client, list_id, segment_1_id):
        response = client.post(f"/list/{list_id}/segment/{segment_1_id}/copy")
        data = response.json()
        assert "Id" in data
        assert data["Id"] != segment_1_id


class TestSegmentDelete:
    """DELETE /list/{listId}/segment/{id} — uses a throwaway segment to avoid breaking other tests."""

    def test_delete_returns_204(self, client, list_id):
        create = client.post(f"/list/{list_id}/segment", json={"ListId": list_id, "Name": "Delete Me"})
        assert create.status_code == 200
        seg_id = create.json()["Id"]
        response = client.delete(f"/list/{list_id}/segment/{seg_id}")
        assert response.status_code == 204
