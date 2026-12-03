from rest_framework import serializers

from ..models import Tenant


class TenantSerializer(serializers.ModelSerializer):

    full_name = serializers.CharField(
        read_only=True,
    )

    class Meta:
        model = Tenant

        fields = [
            "id",
            "first_name",
            "last_name",
            "full_name",
            "email",
            "phone",
            "emergency_contact_name",
            "emergency_contact_phone",
            "notes",
            "is_archived",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "full_name",
            "is_archived",
            "created_at",
            "updated_at",
        ]

    def validate_email(self, value):
        return value.strip().lower()

    def validate_phone(self, value):
        return value.strip()

    def validate_first_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "First name cannot be empty."
            )

        return value