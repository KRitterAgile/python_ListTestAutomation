class TestJobCategoriesCodesActive:
    """GET /job-categories-codes/active"""

    def test_status_200(self, client):
        response = client.get("/job-categories-codes/active")
        assert response.status_code == 200

    def test_returns_list(self, client):
        response = client.get("/job-categories-codes/active")
        assert isinstance(response.json(), list)

    def test_contains_records(self, client):
        response = client.get("/job-categories-codes/active")
        assert len(response.json()) > 0, "Expected at least one job code category"

    def test_records_have_required_fields(self, client):
        response = client.get("/job-categories-codes/active")
        first = response.json()[0]
        for field in ["JobCategoryCode", "JobCategoryDesc", "JobCode", "JobCodeDesc"]:
            assert field in first, f"Missing field: {field}"
