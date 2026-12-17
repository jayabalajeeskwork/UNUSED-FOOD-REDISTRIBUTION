from rest_framework import serializers
from .models import RestaurantProfile, FoodItem

class RestaurantProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantProfile
        exclude = ["user"]

class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = "__all__"
        read_only_fields = ["restaurant"]
