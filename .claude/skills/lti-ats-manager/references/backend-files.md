# Backend Files

Stack: Python 3.12+, Django 5, Django REST Framework, PostgreSQL
Architecture: Service Layer pattern — business logic lives in `services.py`, not in views.

---

## backend/pyproject.toml

```toml
[project]
name = "lti-ats-manager"
version = "0.1.0"
description = "LTI ATS Manager backend"
requires-python = ">=3.12"
dependencies = [
    "django>=5.1",
    "djangorestframework>=3.15",
    "djangorestframework-simplejwt>=5.3",
    "drf-spectacular>=0.27",
    "django-cors-headers>=4.4",
    "django-filter>=24.2",
    "psycopg[binary]>=3.2",
    "python-decouple>=3.8",
    "pillow>=10.4",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "pytest-django>=4.9",
    "pytest-cov>=5.0",
    "factory-boy>=3.3",
    "faker>=28.0",
    "black>=24.8",
    "isort>=5.13",
]

[tool.black]
line-length = 88
target-version = ["py312"]

[tool.isort]
profile = "black"
line_length = 88

[tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = "config.settings.development"
python_files = ["test_*.py", "*_test.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "--cov=apps --cov-report=term-missing"

[tool.coverage.run]
omit = ["*/migrations/*", "*/tests/*", "config/*"]
```

---

## backend/.env.example

```dotenv
DJANGO_SECRET_KEY=change-me-in-production
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=lti_ats_db
DB_USER=lti_user
DB_PASSWORD=lti_password
DB_HOST=db
DB_PORT=5432

JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

---

## backend/config/settings/base.py

```python
from pathlib import Path
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = config("DJANGO_SECRET_KEY")
DEBUG = config("DJANGO_DEBUG", default=False, cast=bool)
ALLOWED_HOSTS = config("DJANGO_ALLOWED_HOSTS", default="localhost").split(",")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third party
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "django_filters",
    "drf_spectacular",
    # Local apps
    "apps.users",
    "apps.candidates",
    "apps.jobs",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": config("DB_NAME"),
        "USER": config("DB_USER"),
        "PASSWORD": config("DB_PASSWORD"),
        "HOST": config("DB_HOST", default="db"),
        "PORT": config("DB_PORT", default="5432"),
    }
}

AUTH_USER_MODEL = "users.User"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "LTI ATS Manager API",
    "DESCRIPTION": "A web application that manages candidates for a job application company.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}

from datetime import timedelta
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(
        minutes=config("JWT_ACCESS_TOKEN_LIFETIME_MINUTES", default=60, cast=int)
    ),
    "REFRESH_TOKEN_LIFETIME": timedelta(
        days=config("JWT_REFRESH_TOKEN_LIFETIME_DAYS", default=7, cast=int)
    ),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "AUTH_HEADER_TYPES": ("Bearer",),
}

CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
```

---

## backend/config/settings/development.py

```python
from .base import *  # noqa

DEBUG = True
CORS_ALLOW_ALL_ORIGINS = True
```

---

## backend/config/settings/production.py

```python
from .base import *  # noqa

DEBUG = False
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
```

---

## backend/config/urls.py

```python
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.users.urls")),
    path("api/candidates/", include("apps.candidates.urls")),
    path("api/jobs/", include("apps.jobs.urls")),
    # Swagger
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
```

---

## backend/config/wsgi.py

```python
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.production")
application = get_wsgi_application()
```

---

## backend/manage.py

```python
#!/usr/bin/env python
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Couldn't import Django.") from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
```

---

## backend/apps/__init__.py

```python
```

---

## backend/apps/candidates/models.py

```python
from django.db import models
from apps.users.models import User


class Candidate(models.Model):
    class Status(models.TextChoices):
        APPLIED = "applied", "Applied"
        SCREENING = "screening", "Screening"
        INTERVIEW = "interview", "Interview"
        OFFER = "offer", "Offer"
        HIRED = "hired", "Hired"
        REJECTED = "rejected", "Rejected"

    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    job = models.ForeignKey("jobs.Job", on_delete=models.SET_NULL, null=True, related_name="candidates")
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="+")
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-applied_at"]

    def __str__(self) -> str:
        return f"{self.full_name} <{self.email}>"
```

---

## backend/apps/candidates/services.py

```python
"""
Service layer for Candidate business logic.
All business logic lives here — views only handle HTTP concerns.
"""
from typing import Any
from django.db.models import QuerySet
from .models import Candidate
from apps.users.models import User


def get_candidates(filters: dict[str, Any] | None = None) -> QuerySet[Candidate]:
    """Return candidates queryset, optionally filtered."""
    qs = Candidate.objects.select_related("job", "created_by")
    if filters:
        if status := filters.get("status"):
            qs = qs.filter(status=status)
        if job_id := filters.get("job_id"):
            qs = qs.filter(job_id=job_id)
    return qs


def create_candidate(data: dict[str, Any], created_by: User) -> Candidate:
    """Create a new candidate record."""
    return Candidate.objects.create(**data, created_by=created_by)


def update_candidate_status(candidate: Candidate, status: str, updated_by: User) -> Candidate:
    """Transition a candidate's status."""
    candidate.status = status
    candidate.save(update_fields=["status", "updated_at"])
    return candidate
```

---

## backend/apps/candidates/serializers.py

```python
from rest_framework import serializers
from .models import Candidate


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = [
            "id", "full_name", "email", "phone",
            "status", "job", "notes", "applied_at", "updated_at",
        ]
        read_only_fields = ["id", "applied_at", "updated_at"]


class CandidateStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=Candidate.Status.choices)
```

---

## backend/apps/candidates/views.py

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.request import Request
from .models import Candidate
from .serializers import CandidateSerializer, CandidateStatusSerializer
from . import services
from apps.users.permissions import IsRecruiterOrAdmin


class CandidateViewSet(viewsets.ModelViewSet):
    serializer_class = CandidateSerializer
    permission_classes = [IsRecruiterOrAdmin]
    filterset_fields = ["status", "job"]
    search_fields = ["full_name", "email"]
    ordering_fields = ["applied_at", "full_name"]

    def get_queryset(self):
        return services.get_candidates()

    def perform_create(self, serializer):
        services.create_candidate(serializer.validated_data, created_by=self.request.user)

    @action(detail=True, methods=["patch"], url_path="status")
    def update_status(self, request: Request, pk=None) -> Response:
        candidate = self.get_object()
        serializer = CandidateStatusSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = services.update_candidate_status(
            candidate, serializer.validated_data["status"], request.user
        )
        return Response(CandidateSerializer(updated).data)
```

---

## backend/apps/candidates/urls.py

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CandidateViewSet

router = DefaultRouter()
router.register(r"", CandidateViewSet, basename="candidate")

urlpatterns = [path("", include(router.urls))]
```

---

## backend/apps/candidates/migrations/__init__.py

```python
```

---

## backend/apps/jobs/models.py

```python
from django.db import models


class Job(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        OPEN = "open", "Open"
        CLOSED = "closed", "Closed"

    title = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.department})"
```

---

## backend/apps/jobs/serializers.py

```python
from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = ["id", "title", "department", "description", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]
```

---

## backend/apps/jobs/views.py

```python
from rest_framework import viewsets
from .models import Job
from .serializers import JobSerializer
from apps.users.permissions import IsRecruiterOrAdmin


class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsRecruiterOrAdmin]
    filterset_fields = ["status", "department"]
    search_fields = ["title", "department"]
```

---

## backend/apps/jobs/urls.py

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobViewSet

router = DefaultRouter()
router.register(r"", JobViewSet, basename="job")

urlpatterns = [path("", include(router.urls))]
```

---

## backend/apps/jobs/migrations/__init__.py

```python
```
