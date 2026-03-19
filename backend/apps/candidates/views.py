from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from apps.users.permissions import IsRecruiterOrAdmin

from . import services
from .models import Candidate
from .serializers import CandidateSerializer, CandidateStatusSerializer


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
