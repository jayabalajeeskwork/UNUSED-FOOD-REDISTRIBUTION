from django.db import models
from django.conf import settings
from django.utils import timezone

class Donation(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        ACCEPTED = "ACCEPTED", "Accepted"
        PICKED_UP = "PICKED_UP", "Picked up"
        DELIVERED = "DELIVERED", "Delivered"
        EXPIRED = "EXPIRED", "Expired"
        CANCELLED = "CANCELLED", "Cancelled"
    restaurant = models.ForeignKey("restaurants.RestaurantProfile", on_delete=models.PROTECT, related_name="donations")
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    pickup_address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    prepared_at = models.DateTimeField()
    available_from = models.DateTimeField()
    expires_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["expires_at"]
    def __str__(self):
        return self.title

class DonationItem(models.Model):
    donation = models.ForeignKey(Donation, on_delete=models.CASCADE, related_name="items")
    food_item = models.ForeignKey("restaurants.FoodItem", on_delete=models.SET_NULL, null=True, blank=True)
    food_name = models.CharField(max_length=120)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=30, default="plates")
    quantity_delivered = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    class Meta:
        ordering = ["id"]
