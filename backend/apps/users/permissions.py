"""
RBAC permission classes.
Extend BasePermission to create role-specific gates.
"""
from rest_framework.permissions import BasePermission
from rest_framework.request import Request
from rest_framework.views import View


class IsAdmin(BasePermission):
    """Only admin users."""

    def has_permission(self, request: Request, view: View) -> bool:
        return bool(request.user and request.user.is_authenticated and request.user.is_admin)


class IsRecruiterOrAdmin(BasePermission):
    """Admin or Recruiter users."""

    def has_permission(self, request: Request, view: View) -> bool:
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in ("admin", "recruiter")
        )


class IsHiringManagerOrAbove(BasePermission):
    """Hiring Manager, Recruiter, or Admin."""

    ALLOWED_ROLES = ("admin", "recruiter", "hiring_manager")

    def has_permission(self, request: Request, view: View) -> bool:
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in self.ALLOWED_ROLES
        )


class IsOwnerOrAdmin(BasePermission):
    """Object-level: owner or admin."""

    def has_object_permission(self, request: Request, view: View, obj) -> bool:
        if request.user.is_admin:
            return True
        return getattr(obj, "created_by_id", None) == request.user.id
