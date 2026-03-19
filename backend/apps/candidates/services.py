"""
Service layer for Candidate business logic.
All business logic lives here — views only handle HTTP concerns.
"""
from typing import Any

from django.db.models import QuerySet

from apps.users.models import User

from .models import Candidate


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
