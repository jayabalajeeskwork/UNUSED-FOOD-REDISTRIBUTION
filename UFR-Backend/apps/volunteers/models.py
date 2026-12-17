from django.db import models
from django.conf import settings


class VolunteerProfile(models.Model):

    class RegistrationType(models.TextChoices):
        INDIVIDUAL = "INDIVIDUAL", "Individual"
        ORGANIZATION = "ORGANIZATION", "Organization"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="volunteer_profile"
    )

    registration_type = models.CharField(
        max_length=20,
        choices=RegistrationType.choices
    )

    # Individual details
    full_name = models.CharField(max_length=150, blank=True)
    aadhaar_number = models.CharField(max_length=12, blank=True)

    # Organization details
    organization_name = models.CharField(max_length=180, blank=True)
    contact_person = models.CharField(max_length=150, blank=True)
    organization_registration_number = models.CharField(
        max_length=100,
        blank=True
    )

    # Common address details
    address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100, default="Tamil Nadu")
    pincode = models.CharField(max_length=10)

    # Volunteer service details
    service_area = models.CharField(max_length=150, blank=True)
    preferred_distance_km = models.PositiveIntegerField(default=10)
    availability_timings = models.CharField(max_length=150, blank=True)
    has_vehicle = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def display_name(self):
        if self.registration_type == self.RegistrationType.ORGANIZATION:
            return self.organization_name
        return self.full_name

    def __str__(self):
        return self.display_name or self.user.username