
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from rest_framework import serializers

from ..models import User, UserRole
from ..models import LandlordProfile, TenantProfile
from ..services.email import send_verification_email


from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer,
)



class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()


class ResetPasswordSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(
        write_only=True,
        validators=[validate_password],
    )


class LoginSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):
        data = super().validate(attrs)

        if not self.user.is_verified:
            raise serializers.ValidationError(
                "Please verify your email before logging in."
            )

        if not self.user.is_active:
            raise serializers.ValidationError(
                "Your account is inactive."
            )

        data["user"] = {
            "id": str(self.user.pk),
            "email": self.user.email,
            "role": self.user.role,
            "is_verified": self.user.is_verified,
        }

        return data

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        validators=[validate_password],
    )

    full_name = serializers.CharField(max_length=150)

    class Meta:
        model = User
        fields = [
            "email",
            "password",
            "phone",
            "role",
            "full_name",
        ]

    def validate_role(self, value):
        if value not in [UserRole.LANDLORD, UserRole.TENANT]:
            raise serializers.ValidationError(
                "Only landlords and tenants can register."
            )
        return value

    @transaction.atomic
    def create(self, validated_data):
        password = validated_data.pop("password")
        full_name = validated_data.pop("full_name")
        role = validated_data["role"]

        user = User.objects.create_user(
            password=password,
            is_verified=False,
            **validated_data,
        )

        if role == UserRole.LANDLORD:
            LandlordProfile.objects.create(
                user=user,
                full_name=full_name,
            )

        elif role == UserRole.TENANT:
            TenantProfile.objects.create(
                user=user,
                full_name=full_name,
            )

        transaction.on_commit(
            lambda: send_verification_email(user)
        )

        return user

class LandlordProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = LandlordProfile
        fields = [
            "id",
            "user",
            "full_name",
            "business_name",
            "address",
            "verification_status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]

class TenantProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = TenantProfile
        fields = [
            "id",
            "user",
            "full_name",
            "address",
            "verified_tenant",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]

class UserSerializer(serializers.ModelSerializer):
    landlord_profile = LandlordProfileSerializer(read_only=True)
    tenant_profile = TenantProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "phone",
            "role",
            "is_verified",
            "landlord_profile",
            "tenant_profile",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_verified", "created_at", "updated_at"]