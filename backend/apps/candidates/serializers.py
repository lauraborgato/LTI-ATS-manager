from rest_framework import serializers

from .models import Candidate


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "status",
            "job",
            "notes",
            "applied_at",
            "updated_at",
        ]
        read_only_fields = ["id", "applied_at", "updated_at"]


class CandidateStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=Candidate.Status.choices)
