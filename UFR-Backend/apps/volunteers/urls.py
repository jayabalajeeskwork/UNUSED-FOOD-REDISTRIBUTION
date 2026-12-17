from django.urls import path
from .views import MyVolunteerProfileView
urlpatterns = [path("profile/", MyVolunteerProfileView.as_view())]
