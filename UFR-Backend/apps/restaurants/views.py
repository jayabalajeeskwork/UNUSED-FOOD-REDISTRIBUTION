
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotFound, PermissionDenied

from apps.accounts.permissions import IsRestaurant
from .models import RestaurantProfile, FoodItem
from .serializers import RestaurantProfileSerializer, FoodItemSerializer


class MyRestaurantProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = RestaurantProfileSerializer
    permission_classes = [IsAuthenticated, IsRestaurant]

    def get_object(self):
        try:
            return RestaurantProfile.objects.get(user=self.request.user)
        except RestaurantProfile.DoesNotExist:
            raise NotFound(
                "Restaurant profile not found. Please contact the administrator."
            )


class FoodItemListCreateView(generics.ListCreateAPIView):
    serializer_class = FoodItemSerializer
    permission_classes = [IsAuthenticated, IsRestaurant]

    def get_queryset(self):
        return FoodItem.objects.filter(
            restaurant__user=self.request.user
        )

    def perform_create(self, serializer):
        try:
            profile = RestaurantProfile.objects.get(
                user=self.request.user
            )
        except RestaurantProfile.DoesNotExist:
            raise NotFound(
                "Restaurant profile not found. Please contact the administrator."
            )

        if not self.request.user.is_active:
            raise PermissionDenied("Your account is not active.")

        serializer.save(restaurant=profile)
