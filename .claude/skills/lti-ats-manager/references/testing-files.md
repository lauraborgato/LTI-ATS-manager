# Testing Files

Backend: pytest + pytest-django + factory-boy
E2E: Playwright (TypeScript)

---

## backend/tests/__init__.py

```python
```

---

## backend/tests/conftest.py

```python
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
```

---

## backend/tests/factories.py

```python
import factory
from factory.django import DjangoModelFactory
from apps.users.models import User
from apps.candidates.models import Candidate
from apps.jobs.models import Job


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@lti.com")
    full_name = factory.Faker("name")
    role = "recruiter"
    password = factory.PostGenerationMethodCall("set_password", "testpass123")


class JobFactory(DjangoModelFactory):
    class Meta:
        model = Job

    title = factory.Faker("job")
    department = factory.Faker("bs")
    status = "open"


class CandidateFactory(DjangoModelFactory):
    class Meta:
        model = Candidate

    full_name = factory.Faker("name")
    email = factory.Sequence(lambda n: f"candidate{n}@example.com")
    phone = factory.Faker("phone_number")
    status = "applied"
    job = factory.SubFactory(JobFactory)
    created_by = factory.SubFactory(UserFactory)
```

---

## backend/tests/test_candidates.py

```python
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
```

---

## backend/tests/test_auth.py

```python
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
```

---

## frontend/playwright.config.ts

```typescript
import { defineConfig, devices } from '@playwright/test'

export default defineConfig({
  testDir: './e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: 'http://localhost:5173',
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
  webServer: {
    command: 'pnpm dev',
    url: 'http://localhost:5173',
    reuseExistingServer: !process.env.CI,
  },
})
```

---

## frontend/e2e/auth.spec.ts

```typescript
import { test, expect } from '@playwright/test'

test.describe('Authentication', () => {
  test('login page renders correctly', async ({ page }) => {
    await page.goto('/login')
    await expect(page.getByRole('heading', { name: 'LTI ATS Manager' })).toBeVisible()
    await expect(page.getByLabel('Email')).toBeVisible()
    await expect(page.getByLabel('Password')).toBeVisible()
  })

  test('unauthenticated user is redirected to login', async ({ page }) => {
    await page.goto('/dashboard')
    await expect(page).toHaveURL('/login')
  })

  test('shows error on invalid credentials', async ({ page }) => {
    await page.goto('/login')
    await page.getByLabel('Email').fill('wrong@example.com')
    await page.getByLabel('Password').fill('wrongpassword')
    await page.getByRole('button', { name: 'Sign in' }).click()
    await expect(page.getByText('Invalid credentials')).toBeVisible()
  })
})
```

---

## frontend/e2e/candidates.spec.ts

```typescript
import { test, expect } from '@playwright/test'

// Helper: log in before tests that need auth
async function loginAsRecruiter(page: any) {
  await page.goto('/login')
  await page.getByLabel('Email').fill('recruiter@lti.com')
  await page.getByLabel('Password').fill('testpass123')
  await page.getByRole('button', { name: 'Sign in' }).click()
  await page.waitForURL('/dashboard')
}

test.describe('Candidates', () => {
  test.beforeEach(async ({ page }) => {
    await loginAsRecruiter(page)
  })

  test('can navigate to candidates list', async ({ page }) => {
    await page.goto('/candidates')
    await expect(page.getByRole('heading', { name: 'Candidates' })).toBeVisible()
  })
})
```
