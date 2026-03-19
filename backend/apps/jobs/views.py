from rest_framework import viewsets

from apps.users.permissions import IsRecruiterOrAdmin

from .models import Job
from .serializers import JobSerializer


class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsRecruiterOrAdmin]
    filterset_fields = ["status", "department"]
    search_fields = ["title", "department"]
