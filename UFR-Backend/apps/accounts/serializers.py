
from django.db import transaction
from django.contrib.auth import authenticate
from rest_framework import serializers

from .models import User
from apps.restaurants.models import RestaurantProfile
from apps.volunteers.models import VolunteerProfile


class UserSerializer(serializers.ModelSerializer):

    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "phone",
            "role",
            "status",
            "created_at"
        ]
        read_only_fields = fields

    def get_role(self, obj):
        if obj.is_superuser:
            return "ADMIN"
        return obj.role


class RegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    # Restaurant fields
    restaurant_name = serializers.CharField(required=False)
    owner_name = serializers.CharField(required=False)
    address = serializers.CharField(required=False)
    city = serializers.CharField(required=False)
    district = serializers.CharField(required=False)
    state = serializers.CharField(
        required=False,
        default="Tamil Nadu"
    )
    pincode = serializers.CharField(required=False)

    restaurant_type = serializers.CharField(
        required=False,
        default="Restaurant"
    )

    fssai_number = serializers.CharField(
        required=False,
        allow_blank=True
    )

    # Volunteer fields
    registration_type = serializers.ChoiceField(
        choices=VolunteerProfile.RegistrationType.choices,
        required=False
    )

    full_name = serializers.CharField(required=False)

    aadhaar_number = serializers.CharField(
        required=False,
        allow_blank=True
    )

    organization_name = serializers.CharField(required=False)
    contact_person = serializers.CharField(required=False)

    organization_registration_number = serializers.CharField(
        required=False,
        allow_blank=True
    )

    service_area = serializers.CharField(
        required=False,
        allow_blank=True
    )

    preferred_distance_km = serializers.IntegerField(
        required=False,
        min_value=1,
        default=10
    )

    availability_timings = serializers.CharField(
        required=False,
        allow_blank=True
    )

    has_vehicle = serializers.BooleanField(
        required=False,
        default=False
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
            "phone",

            # Restaurant
            "restaurant_name",
            "owner_name",
            "address",
            "city",
            "district",
            "state",
            "pincode",
            "restaurant_type",
            "fssai_number",

            # Volunteer
            "registration_type",
            "full_name",
            "aadhaar_number",
            "organization_name",
            "contact_person",
            "organization_registration_number",
            "service_area",
            "preferred_distance_km",
            "availability_timings",
            "has_vehicle"
        ]

    # Username validation
    def validate_username(self, value):

        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "This username is already registered."
            )

        return value

    # Email validation
    def validate_email(self, value):

        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )

        return value

    # Registration validation
    def validate(self, attrs):

        role = self.context.get("role")

        if role not in ["RESTAURANT", "VOLUNTEER"]:
            raise serializers.ValidationError(
                "Invalid registration type."
            )

        common_fields = [
            "address",
            "city",
            "district",
            "state",
            "pincode"
        ]

        # Restaurant validation
        if role == "RESTAURANT":

            required_fields = [
                "restaurant_name",
                "owner_name",
                "address",
                "city",
                "district",
                "pincode"
            ]

            for field in required_fields:

                if not attrs.get(field):
                    raise serializers.ValidationError({
                        field: "This field is required."
                    })

            if not attrs.get("fssai_number"):
                raise serializers.ValidationError({
                    "fssai_number":
                    "Please provide your FSSAI registration number."
                })

        # Volunteer validation
        elif role == "VOLUNTEER":

            for field in common_fields:

                if not attrs.get(field):
                    raise serializers.ValidationError({
                        field: "This field is required."
                    })

            registration_type = attrs.get("registration_type")

            if not registration_type:
                raise serializers.ValidationError({
                    "registration_type":
                    "Choose Individual or Organization."
                })

            # Individual volunteer
            if registration_type == "INDIVIDUAL":

                if not attrs.get("full_name"):
                    raise serializers.ValidationError({
                        "full_name": "Full name is required."
                    })

                aadhaar = attrs.get("aadhaar_number", "")

                if not aadhaar.isdigit() or len(aadhaar) != 12:
                    raise serializers.ValidationError({
                        "aadhaar_number":
                        "Enter a valid 12-digit Aadhaar number."
                    })

            # Organization volunteer
            elif registration_type == "ORGANIZATION":

                if not attrs.get("organization_name"):
                    raise serializers.ValidationError({
                        "organization_name":
                        "Organization name is required."
                    })

                if not attrs.get("contact_person"):
                    raise serializers.ValidationError({
                        "contact_person":
                        "Contact person is required."
                    })

        return attrs

    # Create user and profile
    @transaction.atomic
    def create(self, validated_data):

        role = self.context["role"]

        # Restaurant profile fields
        restaurant_fields = [
            "restaurant_name",
            "owner_name",
            "address",
            "city",
            "district",
            "state",
            "pincode",
            "restaurant_type",
            "fssai_number"
        ]

        # Volunteer profile fields
        volunteer_fields = [
            "registration_type",
            "full_name",
            "aadhaar_number",
            "organization_name",
            "contact_person",
            "organization_registration_number",
            "address",
            "city",
            "district",
            "state",
            "pincode",
            "service_area",
            "preferred_distance_km",
            "availability_timings",
            "has_vehicle"
        ]

        profile_data = {}

        # Restaurant registration
        if role == "RESTAURANT":

            for field in restaurant_fields:

                if field in validated_data:
                    profile_data[field] = validated_data.pop(field)

            # Remove volunteer-only fields
            for field in volunteer_fields:
                validated_data.pop(field, None)

        # Volunteer registration
        elif role == "VOLUNTEER":

            for field in volunteer_fields:

                if field in validated_data:
                    profile_data[field] = validated_data.pop(field)

            # Remove restaurant-only fields
            for field in restaurant_fields:
                validated_data.pop(field, None)

        # Create user
        user = User.objects.create_user(
            **validated_data,
            role=role,
            status=User.AccountStatus.PENDING,
            is_active=True
        )

        # Create restaurant profile
        if role == "RESTAURANT":

            RestaurantProfile.objects.create(
                user=user,
                **profile_data
            )

        # Create volunteer profile
        elif role == "VOLUNTEER":

            VolunteerProfile.objects.create(
                user=user,
                **profile_data
            )

        return user


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        username = attrs["username"].strip()
        password = attrs["password"]

        user = authenticate(
            username=username,
            password=password
        )

        # Login using email
        if not user:

            user = User.objects.filter(
                email__iexact=username
            ).first()

            if user and not user.check_password(password):
                user = None

        if not user:
            raise serializers.ValidationError({
                "detail":
                "Invalid username/email or password."
            })

        # Check account enabled
        if not user.is_active:
            raise serializers.ValidationError({
                "detail":
                "Your account is disabled. Contact the administrator."
            })

        # Check admin approval
        if (
            not user.is_superuser
            and user.status != User.AccountStatus.ACTIVE
        ):

            messages = {
                "PENDING":
                "Your account is waiting for admin approval.",

                "REJECTED":
                "Your registration was rejected. Contact the administrator.",

                "SUSPENDED":
                "Your account is suspended. Contact the administrator."
            }

            raise serializers.ValidationError({
                "detail": messages.get(
                    user.status,
                    "Your account is not active. Contact the administrator."
                )
            })

        attrs["user"] = user

        return attrs
