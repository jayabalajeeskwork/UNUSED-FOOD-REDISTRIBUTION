from django.utils import timezone
from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.accounts.permissions import IsRestaurant, IsVolunteer, IsAdminUserRole
from apps.restaurants.models import RestaurantProfile
from .models import Donation
from .serializers import DonationSerializer

class DonationListCreateView(generics.ListCreateAPIView):
    serializer_class = DonationSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        qs = Donation.objects.select_related("restaurant").prefetch_related("items")
        if user.role == "RESTAURANT":
            return qs.filter(restaurant__user=user)
        if user.role == "VOLUNTEER":
            qs = qs.filter(status=Donation.Status.AVAILABLE, expires_at__gt=timezone.now())
            pincode = self.request.query_params.get("pincode")
            city = self.request.query_params.get("city")
            district = self.request.query_params.get("district")
            if pincode: return qs.filter(pincode=pincode)
            if city: return qs.filter(city__iexact=city)
            if district: return qs.filter(district__iexact=district)
            return qs
        return qs
    def perform_create(self, serializer):
        if self.request.user.role != "RESTAURANT":
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Only restaurants can create donations.")
        profile = RestaurantProfile.objects.get(user=self.request.user)
        serializer.save(restaurant=profile)

class DonationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = DonationSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if user.role == "RESTAURANT":
            return Donation.objects.filter(restaurant__user=user)
        if user.role == "ADMIN" or user.is_superuser:
            return Donation.objects.all()
        return Donation.objects.filter(status=Donation.Status.AVAILABLE)
    def perform_destroy(self, instance):
        from rest_framework.exceptions import ValidationError
        if instance.status != Donation.Status.AVAILABLE:
            raise ValidationError("Only available donations can be deleted.")
        instance.status = Donation.Status.CANCELLED
        instance.save()
