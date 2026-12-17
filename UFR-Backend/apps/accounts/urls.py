from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    RegisterView,
    LoginView,
    MeView,
    AdminUserListView,
    AdminUserStatusView
)


urlpatterns = [

    # Registration
    path(
        "register/<str:role>/",
        RegisterView.as_view(),
        name="register"
    ),

    # Login
    path(
        "login/",
        LoginView.as_view(),
        name="login"
    ),

    # JWT refresh
    path(
        "token/refresh/",
        TokenRefreshView.as_view(),
        name="token-refresh"
    ),

    # Logged-in user profile
    path(
        "me/",
        MeView.as_view(),
        name="my-profile"
    ),

    # Admin user management
    path(
        "admin/users/",
        AdminUserListView.as_view(),
        name="admin-users"
    ),

    path(
        "admin/users/<int:pk>/status/",
        AdminUserStatusView.as_view(),
        name="admin-user-status"
    ),
]