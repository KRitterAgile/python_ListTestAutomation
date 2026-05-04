class TestOutputFieldCreate:
    """POST /list/{listId}/output-field — shape assertions on the session fixture response."""

    def test_response_has_id(self, output_field):
        assert "Id" in output_field

    def test_response_has_field_id(self, output_field):
        assert "FieldId" in output_field

    def test_field_id_matches_payload(self, output_field):
        assert output_field["FieldId"] == 75


class TestOutputFieldsGetForList:
    """GET /list/{listId}/output-fields"""

    def test_status_200(self, client, list_id):
        response = client.get(f"/list/{list_id}/output-fields")
        assert response.status_code == 200

    def test_returns_list(self, client, list_id):
        response = client.get(f"/list/{list_id}/output-fields")
        assert isinstance(response.json(), list)

    def test_contains_created_field(self, client, list_id, output_field_id):
        response = client.get(f"/list/{list_id}/output-fields")
        ids = [f["Id"] for f in response.json()]
        assert output_field_id in ids, f"Output field {output_field_id} not found in list output fields"


class TestOutputFieldsResort:
    """PUT /list/{listId}/output-fields/resort — adds a second field, resorts, then cleans up."""

    def test_resort_returns_200(self, client, list_id):
        second = client.post(f"/list/{list_id}/output-field", json={"fieldId": 71})
        assert second.status_code == 200
        response = client.put(f"/list/{list_id}/output-fields/resort", json={"FieldIds": [71, 75]})
        assert response.status_code == 200

    def test_resort_returns_list(self, client, list_id):
        response = client.put(f"/list/{list_id}/output-fields/resort", json={"FieldIds": [71, 75]})
        assert isinstance(response.json(), list)


class TestOutputFieldDelete:
    """DELETE /list/{listId}/output-field/{fieldId} — uses a throwaway field."""

    def test_delete_returns_200(self, client, list_id):
        create = client.post(f"/list/{list_id}/output-field", json={"fieldId": 72})
        assert create.status_code == 200
        field_id = create.json()["FieldId"]
        response = client.delete(f"/list/{list_id}/output-field/{field_id}")
        assert response.status_code == 200
