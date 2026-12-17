from django.db.models import Q

from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, ActivityLog
from .serializers import (
    RegistrationSerializer,
    LoginSerializer,
    UserSerializer
)
from .permissions import IsAdminUserRole


class RegisterView(generics.CreateAPIView):

    serializer_class = RegistrationSerializer
    permission_classes = [permissions.AllowAny]

    def get_serializer_context(self):
        context = super().get_serializer_context()

        context["role"] = self.kwargs["role"].upper()

        return context

    def create(self, request, *args, **kwargs):

        role = self.kwargs["role"].upper()

        if role not in ["RESTAURANT", "VOLUNTEER"]:
            return Response(
                {"detail": "Invalid registration type."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        return Response(
            {
                "message": (
                    "Registration submitted successfully. "
                    "Your account is waiting for admin approval."
                ),
                "user": UserSerializer(user).data
            },
            status=status.HTTP_201_CREATED
        )


class LoginView(APIView):

    permission_classes = [permissions.AllowAny]

    def post(self, request):

        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        refresh["role"] = (
            "ADMIN" if user.is_superuser else user.role
        )

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": UserSerializer(user).data
        })


class MeView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)


class AdminUserListView(generics.ListAPIView):

    serializer_class = UserSerializer
    permission_classes = [IsAdminUserRole]

    queryset = User.objects.all().order_by("-created_at")

    def get_queryset(self):

        qs = super().get_queryset()

        role = self.request.query_params.get("role")
        status_value = self.request.query_params.get("status")
        search = self.request.query_params.get("search")

        if role:
            qs = qs.filter(role=role)

        if status_value:
            qs = qs.filter(status=status_value)

        if search:
            qs = qs.filter(
                Q(username__icontains=search)
                | Q(email__icontains=search)
                | Q(phone__icontains=search)
                | Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
            )

        return qs


class AdminUserStatusView(APIView):

    permission_classes = [IsAdminUserRole]

    def patch(self, request, pk):

        user = generics.get_object_or_404(User, pk=pk)

        new_status = request.data.get("status")

        allowed_statuses = [
            choice[0]
            for choice in User.AccountStatus.choices
        ]

        if new_status not in allowed_statuses:
            raise ValidationError({
                "status": "Invalid account status."
            })

        if user.is_superuser:
            return Response(
                {"detail": "Superuser status cannot be changed here."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if user.id == request.user.id:
            return Response(
                {"detail": "You cannot change your own account status here."},
                status=status.HTTP_400_BAD_REQUEST
            )

        old_status = user.status

        user.status = new_status
        user.save(update_fields=["status", "updated_at"])

        ActivityLog.objects.create(
            user=request.user,
            action="USER_STATUS_CHANGED",
            details=(
                f"User {user.id}: {old_status} -> {new_status}"
            )
        )

        return Response(UserSerializer(user).data)