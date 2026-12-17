from rest_framework import serializers
from django.utils import timezone
from .models import Donation, DonationItem

class DonationItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonationItem
        fields = ["id", "food_item", "food_name", "quantity", "unit", "quantity_delivered"]
        read_only_fields = ["id", "quantity_delivered"]

class DonationSerializer(serializers.ModelSerializer):
    items = DonationItemSerializer(many=True)
    restaurant_name = serializers.CharField(source="restaurant.restaurant_name", read_only=True)
    class Meta:
        model = Donation
        fields = ["id", "restaurant", "restaurant_name", "title", "description", "pickup_address",
                  "city", "district", "pincode", "prepared_at", "available_from", "expires_at",
                  "status", "items", "created_at"]
        read_only_fields = ["id", "restaurant", "status", "created_at"]

    def validate(self, data):
        if data["expires_at"] <= timezone.now():
            raise serializers.ValidationError({"expires_at": "Expiry must be in the future."})
        if data["expires_at"] <= data["available_from"]:
            raise serializers.ValidationError({"expires_at": "Expiry must be after availability time."})
        return data

    def create(self, validated_data):
        items = validated_data.pop("items")
        donation = Donation.objects.create(**validated_data)
        for item in items:
            DonationItem.objects.create(donation=donation, **item)
        return donation

    def update(self, instance, validated_data):
        items = validated_data.pop("items", None)
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        if items is not None:
            instance.items.all().delete()
            for item in items:
                DonationItem.objects.create(donation=instance, **item)
        return instance
