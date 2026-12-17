from django.db import models
from django.conf import settings

class RestaurantProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="restaurant_profile")
    restaurant_name = models.CharField(max_length=180)
    owner_name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100, default="Tamil Nadu")
    pincode = models.CharField(max_length=10)
    restaurant_type = models.CharField(max_length=50, default="Restaurant")
    fssai_number = models.CharField(max_length=50, blank=True)
    license_document = models.FileField(upload_to="restaurant_licenses/", blank=True, null=True)
    verification_status = models.CharField(max_length=20, default="PENDING")
    operating_hours = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.restaurant_name

class FoodItem(models.Model):
    restaurant = models.ForeignKey(RestaurantProfile, on_delete=models.CASCADE, related_name="food_items")
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=80, blank=True)
    default_unit = models.CharField(max_length=30, default="plates")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name
