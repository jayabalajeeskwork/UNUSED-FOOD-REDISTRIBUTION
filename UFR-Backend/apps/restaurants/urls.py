from django.urls import path
from .views import MyRestaurantProfileView, FoodItemListCreateView
urlpatterns = [
    path("profile/", MyRestaurantProfileView.as_view()),
    path("food-items/", FoodItemListCreateView.as_view()),
]
