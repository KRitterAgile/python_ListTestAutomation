class TestSegmentDetailCreateDiscrete:
    """POST /segment/{segmentId}/segment-detail — Discrete variant."""

    def test_response_has_id(self, segment_detail_discrete):
        assert "Id" in segment_detail_discrete

    def test_response_has_data_definition(self, segment_detail_discrete):
        assert "DataDefinitionDTO" in segment_detail_discrete


class TestSegmentDetailCreateRange:
    """POST /segment/{segmentId}/segment-detail — Range variant."""

    def test_response_has_id(self, segment_detail_range):
        assert "Id" in segment_detail_range

    def test_response_has_data_definition(self, segment_detail_range):
        assert "DataDefinitionDTO" in segment_detail_range


class TestSegmentDetailCreateZipRadius:
    """POST /segment/{segmentId}/segment-detail — Zip Radius variant."""

    def test_response_has_id(self, segment_detail_zip_radius):
        assert "Id" in segment_detail_zip_radius

    def test_response_has_data_definition(self, segment_detail_zip_radius):
        assert "DataDefinitionDTO" in segment_detail_zip_radius


class TestSegmentDetailGetById:
    """GET /segment/{segmentId}/segment-detail/{id}"""

    def test_discrete_status_200(self, client, segment_1_id, segment_detail_discrete_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/{segment_detail_discrete_id}")
        assert response.status_code == 200

    def test_discrete_id_matches(self, client, segment_1_id, segment_detail_discrete_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/{segment_detail_discrete_id}")
        assert response.json()["Id"] == segment_detail_discrete_id

    def test_range_status_200(self, client, segment_2_id, segment_detail_range_id):
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{segment_detail_range_id}")
        assert response.status_code == 200

    def test_zip_radius_status_200(self, client, segment_2_id, segment_detail_zip_radius_id):
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{segment_detail_zip_radius_id}")
        assert response.status_code == 200


class TestSegmentDetailUpdateDiscrete:
    """PUT /segment/{segmentId}/segment-detail — Discrete variant."""

    def test_status_200(self, client, segment_1_id, segment_detail_discrete_id):
        payload = {
            "SegmentId": segment_1_id,
            "Id": segment_detail_discrete_id,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["40", "41"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Exclude",
        }
        response = client.put(f"/segment/{segment_1_id}/segment-detail", json=payload)
        assert response.status_code == 200

    def test_values_reflect_update(self, client, segment_1_id, segment_detail_discrete_id):
        payload = {
            "SegmentId": segment_1_id,
            "Id": segment_detail_discrete_id,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["40", "41"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Exclude",
        }
        response = client.put(f"/segment/{segment_1_id}/segment-detail", json=payload)
        data = response.json()
        assert "40" in data.get("Values", [])


class TestSegmentDetailUpdateRange:
    """PUT /segment/{segmentId}/segment-detail — Range variant."""

    def test_status_200(self, client, segment_2_id, segment_detail_range_id):
        payload = {
            "SegmentId": segment_2_id,
            "Id": segment_detail_range_id,
            "SegmentType": "RANGE",
            "LowValue": "50000",
            "HighValue": "100000",
            "DataDefinitionDTO": {"FieldId": 193},
            "Restriction": "Exclude",
        }
        response = client.put(f"/segment/{segment_2_id}/segment-detail", json=payload)
        assert response.status_code == 200


class TestSegmentDetailUpdateZipRadius:
    """PUT /segment/{segmentId}/segment-detail — Zip Radius variant."""

    def test_status_200(self, client, segment_2_id, segment_detail_zip_radius_id):
        payload = {
            "SegmentId": segment_2_id,
            "Id": segment_detail_zip_radius_id,
            "SegmentType": "ZIPRADIUS",
            "ZipCode": "67337",
            "Radius": "80",
            "DataDefinitionDTO": {"FieldId": 204},
            "Restriction": "Include",
        }
        response = client.put(f"/segment/{segment_2_id}/segment-detail", json=payload)
        assert response.status_code == 200


class TestSegmentDetailDelete:
    """DELETE /segment/{segmentId}/segment-detail/{id} — uses throwaway details."""

    def test_delete_discrete_returns_200(self, client, segment_1_id):
        payload = {
            "SegmentId": segment_1_id,
            "Id": 0,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["99"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Include",
        }
        create = client.post(f"/segment/{segment_1_id}/segment-detail", json=payload)
        assert create.status_code == 200
        detail_id = create.json()["Id"]
        response = client.delete(f"/segment/{segment_1_id}/segment-detail/{detail_id}")
        assert response.status_code == 200
