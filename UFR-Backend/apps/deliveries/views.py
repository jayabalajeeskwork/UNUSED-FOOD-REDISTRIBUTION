from django.utils import timezone
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError, PermissionDenied
from apps.volunteers.models import VolunteerProfile
from apps.donations.models import Donation
from apps.accounts.permissions import IsVolunteer
from .models import VolunteerAssignment, DonationStatusHistory
from .serializers import AssignmentSerializer

class AssignmentListView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        qs = VolunteerAssignment.objects.select_related("donation", "volunteer")
        if request.user.role == "VOLUNTEER":
            qs = qs.filter(volunteer__user=request.user)
        elif request.user.role == "RESTAURANT":
            qs = qs.filter(donation__restaurant__user=request.user)
        elif not (request.user.role == "ADMIN" or request.user.is_superuser):
            raise PermissionDenied()
        return Response(AssignmentSerializer(qs, many=True).data)

class AcceptDonationView(APIView):
    permission_classes = [IsAuthenticated, IsVolunteer]
    @transaction.atomic
    def post(self, request, donation_id):
        donation = Donation.objects.select_for_update().filter(pk=donation_id).first()
        if not donation:
            return Response({"detail": "Donation not found."}, status=404)
        if donation.status != Donation.Status.AVAILABLE or donation.expires_at <= timezone.now():
            raise ValidationError("This donation is no longer available.")
        volunteer = VolunteerProfile.objects.get(user=request.user)
        assignment = VolunteerAssignment.objects.create(donation=donation, volunteer=volunteer)
        old = donation.status
        donation.status = Donation.Status.ACCEPTED
        donation.save()
        DonationStatusHistory.objects.create(donation=donation, changed_by=request.user,
                                             old_status=old, new_status=donation.status)
        return Response(AssignmentSerializer(assignment).data, status=status.HTTP_201_CREATED)

class UpdateAssignmentView(APIView):
    permission_classes = [IsAuthenticated, IsVolunteer]
    @transaction.atomic
    def patch(self, request, assignment_id):
        assignment = VolunteerAssignment.objects.select_for_update().filter(
            pk=assignment_id, volunteer__user=request.user).first()
        if not assignment:
            return Response({"detail": "Assignment not found."}, status=404)
        action = request.data.get("status")
        donation = assignment.donation
        old = donation.status
        if action == "REJECTED" and assignment.status == "ACCEPTED":
            assignment.status = "REJECTED"
            assignment.save()
            if donation.expires_at > timezone.now():
                donation.status = Donation.Status.AVAILABLE
                donation.save()
        elif action == "PICKED_UP" and assignment.status == "ACCEPTED":
            assignment.status = "PICKED_UP"
            donation.status = Donation.Status.PICKED_UP
            assignment.save()
            donation.save()
        elif action == "DELIVERED" and assignment.status == "PICKED_UP":
            assignment.status = "DELIVERED"
            assignment.completed_at = timezone.now()
            donation.status = Donation.Status.DELIVERED
            assignment.save()
            donation.save()
        else:
            raise ValidationError("Invalid status transition.")
        DonationStatusHistory.objects.create(donation=donation, changed_by=request.user,
                                             old_status=old, new_status=donation.status)
        return Response(AssignmentSerializer(assignment).data)
