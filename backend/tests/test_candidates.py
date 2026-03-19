import pytest
from rest_framework import status

from .factories import CandidateFactory, JobFactory


@pytest.mark.django_db
class TestCandidateList:
    def test_unauthenticated_returns_401(self, api_client):
        response = api_client.get("/api/candidates/")
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_recruiter_can_list_candidates(self, auth_client):
        CandidateFactory.create_batch(3)
        response = auth_client.get("/api/candidates/")
        assert response.status_code == status.HTTP_200_OK
        assert response.data["count"] == 3

    def test_filter_by_status(self, auth_client):
        CandidateFactory(status="hired")
        CandidateFactory(status="applied")
        response = auth_client.get("/api/candidates/?status=hired")
        assert response.status_code == status.HTTP_200_OK
        assert response.data["count"] == 1


@pytest.mark.django_db
class TestCandidateCreate:
    def test_create_candidate(self, auth_client):
        job = JobFactory()
        payload = {
            "full_name": "Jane Doe",
            "email": "jane@example.com",
            "phone": "555-0100",
            "status": "applied",
            "job": job.id,
        }
        response = auth_client.post("/api/candidates/", payload)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["email"] == "jane@example.com"

    def test_duplicate_email_fails(self, auth_client):
        CandidateFactory(email="jane@example.com")
        job = JobFactory()
        payload = {"full_name": "Jane Doe", "email": "jane@example.com", "job": job.id}
        response = auth_client.post("/api/candidates/", payload)
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestCandidateStatusUpdate:
    def test_update_status(self, auth_client):
        from .factories import CandidateFactory

        candidate = CandidateFactory(status="applied")
        response = auth_client.patch(
            f"/api/candidates/{candidate.id}/status/", {"status": "interview"}
        )
        assert response.status_code == status.HTTP_200_OK
        assert response.data["status"] == "interview"
