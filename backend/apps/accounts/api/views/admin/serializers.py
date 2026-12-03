
from rest_framework import serializers

from ....models import (
    User,
    LandlordProfile,
    TenantProfile,
)


class LandlordProfileAdminSerializer(serializers.ModelSerializer):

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

        read_only_fields = [
            "id",
            "user",
            "created_at",
            "updated_at",
        ]


class TenantProfileAdminSerializer(serializers.ModelSerializer):

    class Meta:
        model = TenantProfile

        fields = [
            "id",
            "user",
            "full_name",
            "permanent_address",
            "verified_tenant",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "user",
            "created_at",
            "updated_at",
        ]


class UserAdminSerializer(serializers.ModelSerializer):

    landlord_profile = LandlordProfileAdminSerializer(
        read_only=True
    )

    tenant_profile = TenantProfileAdminSerializer(
        read_only=True
    )

    class Meta:
        model = User

        fields = [
            "id",
            "email",
            "phone",
            "first_name",
            "last_name",
            "role",
            "is_active",
            "is_verified",
            "landlord_profile",
            "tenant_profile",
            "date_joined",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "date_joined",
            "created_at",
            "updated_at",
        ]
