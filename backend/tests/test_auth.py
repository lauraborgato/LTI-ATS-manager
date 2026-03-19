import pytest
from rest_framework import status


@pytest.mark.django_db
class TestAuthEndpoints:
    def test_obtain_token(self, api_client, recruiter_user):
        response = api_client.post(
            "/api/auth/token/",
            {"email": "recruiter@lti.com", "password": "testpass123"},
        )
        assert response.status_code == status.HTTP_200_OK
        assert "access" in response.data
        assert "refresh" in response.data

    def test_invalid_credentials(self, api_client):
        response = api_client.post(
            "/api/auth/token/",
            {"email": "wrong@lti.com", "password": "wrongpass"},
        )
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_me_returns_user_profile(self, auth_client, recruiter_user):
        response = auth_client.get("/api/auth/me/")
        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == "recruiter@lti.com"
        assert response.data["role"] == "recruiter"
