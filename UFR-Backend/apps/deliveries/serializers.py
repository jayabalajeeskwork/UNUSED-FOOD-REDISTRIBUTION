from rest_framework import serializers
from .models import VolunteerAssignment, DonationStatusHistory

class AssignmentSerializer(serializers.ModelSerializer):
    donation_title = serializers.CharField(source="donation.title", read_only=True)
    volunteer_name = serializers.CharField(source="volunteer.display_name", read_only=True)
    class Meta:
        model = VolunteerAssignment
        fields = ["id", "donation", "donation_title", "volunteer", "volunteer_name", "status", "accepted_at", "completed_at"]
        read_only_fields = ["id", "volunteer", "status", "accepted_at", "completed_at"]

class StatusHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DonationStatusHistory
        fields = "__all__"
