import pytest
from rest_framework.test import APIClient

from apps.users.models import User


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_user(db):
    return User.objects.create_user(
        email="admin@lti.com",
        password="testpass123",
        full_name="Admin User",
        role="admin",
        is_staff=True,
    )


@pytest.fixture
def recruiter_user(db):
    return User.objects.create_user(
        email="recruiter@lti.com",
        password="testpass123",
        full_name="Recruiter User",
        role="recruiter",
    )


@pytest.fixture
def candidate_user(db):
    return User.objects.create_user(
        email="candidate@lti.com",
        password="testpass123",
        full_name="Candidate User",
        role="candidate",
    )


@pytest.fixture
def auth_client(api_client, recruiter_user):
    """API client authenticated as a recruiter."""
    api_client.force_authenticate(user=recruiter_user)
    return api_client


@pytest.fixture
def admin_client(api_client, admin_user):
    """API client authenticated as admin."""
    api_client.force_authenticate(user=admin_user)
    return api_client
