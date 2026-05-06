class TestSegmentDetailCreateDiscrete:
    """POST /segment/{segmentId}/segment-detail — Discrete variant."""

    def test_response_has_id(self, segment_detail_discrete):
        assert "Id" in segment_detail_discrete

    def test_response_has_data_definition(self, segment_detail_discrete):
        assert "DataDefinitionDTO" in segment_detail_discrete

    def test_response_has_status(self, segment_detail_discrete):
        assert "Status" in segment_detail_discrete
        assert segment_detail_discrete["Status"] == "ACTIVE"

class TestSegmentDetailCreateRange:
    """POST /segment/{segmentId}/segment-detail — Range variant."""

    def test_response_has_id(self, segment_detail_range):
        assert "Id" in segment_detail_range

    def test_response_has_data_definition(self, segment_detail_range):
        assert "DataDefinitionDTO" in segment_detail_range

    def test_response_has_status(self, segment_detail_range):
        assert "Status" in segment_detail_range
        assert segment_detail_range["Status"] == "ACTIVE"


class TestSegmentDetailCreateZipRadius:
    """POST /segment/{segmentId}/segment-detail — Zip Radius variant."""

    def test_response_has_id(self, segment_detail_zip_radius):
        assert "Id" in segment_detail_zip_radius

    def test_response_has_data_definition(self, segment_detail_zip_radius):
        assert "DataDefinitionDTO" in segment_detail_zip_radius

    def test_response_has_status(self, segment_detail_zip_radius):
        assert "Status" in segment_detail_zip_radius
        assert segment_detail_zip_radius["Status"] == "ACTIVE"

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

    def test_range_id_matches(self, client, segment_2_id, segment_detail_range_id):
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{segment_detail_range_id}")
        assert response.json()["Id"] == segment_detail_range_id

    def test_zip_radius_status_200(self, client, segment_2_id, segment_detail_zip_radius_id):
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{segment_detail_zip_radius_id}")
        assert response.status_code == 200

    def test_zip_radius_id_matches(self, client, segment_2_id, segment_detail_zip_radius_id):
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{segment_detail_zip_radius_id}")
        assert response.json()["Id"] == segment_detail_zip_radius_id

class TestSegmentDetailGetByIdUnhappyPath:
    """GET /segment/{segmentId}/segment-detail/{id} — invalid inputs and missing records."""

    _INT_MAX = 2_147_483_647

    def test_detail_id_zero_returns_400(self, client, segment_1_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/0")
        assert response.status_code == 400

    def test_detail_id_negative_returns_400(self, client, segment_1_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/-1")
        assert response.status_code == 400

    def test_detail_id_over_int_max_returns_400(self, client, segment_1_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/{self._INT_MAX + 1}")
        assert response.status_code == 400

    def test_segment_id_zero_returns_400(self, client, segment_detail_discrete_id):
        response = client.get(f"/segment/0/segment-detail/{segment_detail_discrete_id}")
        assert response.status_code == 400

    def test_segment_id_negative_returns_400(self, client, segment_detail_discrete_id):
        response = client.get(f"/segment/-1/segment-detail/{segment_detail_discrete_id}")
        assert response.status_code == 400

    def test_nonexistent_detail_id_returns_404(self, client, segment_1_id):
        response = client.get(f"/segment/{segment_1_id}/segment-detail/999999999")
        assert response.status_code == 404

    def test_deleted_detail_returns_404(self, client, segment_2_id):
        payload = {
            "SegmentId": segment_2_id,
            "Id": 0,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["99"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Include",
            "Status": "ACTIVE"
        }
        create = client.post(f"/segment/{segment_2_id}/segment-detail", json=payload)
        assert create.status_code == 200
        detail_id = create.json()["Id"]
        client.delete(f"/segment/{segment_2_id}/segment-detail/{detail_id}")
        response = client.get(f"/segment/{segment_2_id}/segment-detail/{detail_id}")
        assert response.status_code == 404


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
            "Status": "ACTIVE"
        }
        response = client.put(f"/segment/{segment_1_id}/segment-detail", json=payload)
        assert response.status_code == 200

    def test_values_reflect_update(self, client, segment_1_id, segment_detail_discrete_id):
        payload = {
            "SegmentId": segment_1_id,
            "Id": segment_detail_discrete_id,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["40", "99"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Exclude",
            "Status": "ACTIVE"
        }
        response = client.put(f"/segment/{segment_1_id}/segment-detail", json=payload)
        data = response.json()
        job_codes = data.get("JobCodes", [])
        assert 40 in job_codes
        assert 99 in job_codes
        assert 41 not in job_codes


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
            "Status": "ACTIVE"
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
            "Status": "ACTIVE"
        }
        response = client.put(f"/segment/{segment_2_id}/segment-detail", json=payload)
        assert response.status_code == 200


class TestSegmentDetailDelete:
    """DELETE /segment/{segmentId}/segment-detail/{id} — uses throwaway details."""

    def test_delete_discrete_returns_204(self, client, segment_1_id):
        payload = {
            "SegmentId": segment_1_id,
            "Id": 0,
            "SegmentType": "DISCRETE",
            "SegmentSubType": "PERSONNEL",
            "Values": ["99"],
            "DataDefinitionDTO": {"FieldId": 75},
            "Restriction": "Include",
            "Status": "ACTIVE"
        }
        create = client.post(f"/segment/{segment_1_id}/segment-detail", json=payload)
        assert create.status_code == 200
        detail_id = create.json()["Id"]
        response = client.delete(f"/segment/{segment_1_id}/segment-detail/{detail_id}")
        assert response.status_code == 204
