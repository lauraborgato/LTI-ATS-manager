# Swagger / OpenAPI Files

Tool: drf-spectacular (already installed via pyproject.toml)
Config is already wired in `config/settings/base.py` and `config/urls.py`.

This file contains additional customization and decorator examples.

---

## How drf-spectacular is configured

In `config/settings/base.py`:
```python
SPECTACULAR_SETTINGS = {
    "TITLE": "LTI ATS Manager API",
    "DESCRIPTION": "A web application that manages candidates for a job application company.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}
```

In `config/urls.py`:
```python
path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
```

Access at: http://localhost:8000/api/docs/

---

## How to document API endpoints with @extend_schema

Add docstrings and `@extend_schema` decorators to views for richer Swagger output:

```python
# backend/apps/candidates/views.py (extended with docs)
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

@extend_schema_view(
    list=extend_schema(
        summary="List candidates",
        description="Returns a paginated list of all candidates. Supports filtering by status and job.",
        parameters=[
            OpenApiParameter("status", OpenApiTypes.STR, description="Filter by status"),
            OpenApiParameter("job", OpenApiTypes.INT, description="Filter by job ID"),
        ],
    ),
    create=extend_schema(
        summary="Create candidate",
        description="Create a new candidate record.",
    ),
    retrieve=extend_schema(summary="Get candidate"),
    update=extend_schema(summary="Update candidate"),
    partial_update=extend_schema(summary="Partial update candidate"),
    destroy=extend_schema(summary="Delete candidate"),
)
class CandidateViewSet(viewsets.ModelViewSet):
    ...

    @extend_schema(
        summary="Update candidate status",
        request=CandidateStatusSerializer,
        responses={200: CandidateSerializer},
    )
    @action(detail=True, methods=["patch"], url_path="status")
    def update_status(self, request, pk=None):
        ...
```

---

## backend/apps/users/views.py (extended with docs)

```python
from drf_spectacular.utils import extend_schema

class RegisterView(generics.CreateAPIView):
    @extend_schema(
        summary="Register a new user",
        description="Creates a new user account. Returns the created user without the password.",
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class MeView(APIView):
    @extend_schema(
        summary="Get current user",
        responses={200: UserSerializer},
    )
    def get(self, request):
        ...
```

---

## Generating the schema file (optional for CI)

```bash
# Generate openapi.yml for use in frontend codegen or contract testing
cd backend && uv run python manage.py spectacular --file openapi.yml
```

Add to CI to ensure schema stays in sync:
```yaml
- name: Check OpenAPI schema is up to date
  run: |
    cd backend
    uv run python manage.py spectacular --file /tmp/openapi.yml
    diff openapi.yml /tmp/openapi.yml
```
