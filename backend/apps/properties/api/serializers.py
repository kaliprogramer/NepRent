from rest_framework import serializers

from ..models import Building, Floor, Unit
from ..services import (
    create_building,
    create_floor,
    create_unit,
)


class BuildingSerializer(serializers.ModelSerializer):

    landlord = serializers.PrimaryKeyRelatedField(
        read_only=True
    )

    class Meta:
        model = Building

        fields = [
            "id",
            "landlord",
            "name",
            "description",
            "address",
            "city",
            "district",
            "province",
            "country",
            "postal_code",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "landlord",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):

        return create_building(
            landlord=self.context["request"].user,
            **validated_data,
        )


class FloorSerializer(serializers.ModelSerializer):

    building = serializers.PrimaryKeyRelatedField(
        queryset=Building.objects.none()
    )

    class Meta:
        model = Floor

        fields = [
            "id",
            "building",
            "floor_number",
            "name",
            "description",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        request = self.context.get("request")

        if request and request.user.is_authenticated:
            self.fields["building"].queryset = Building.objects.filter(
                landlord=request.user
            )

    def create(self, validated_data):

        return create_floor(
            user=self.context["request"].user,
            **validated_data,
        )


class UnitSerializer(serializers.ModelSerializer):

    floor = serializers.PrimaryKeyRelatedField(
        queryset=Floor.objects.none()
    )

    building_name = serializers.CharField(
        source="floor.building.name",
        read_only=True,
    )

    class Meta:
        model = Unit

        fields = [
            "id",
            "floor",
            "building_name",
            "unit_number",
            "unit_type",
            "description",
            "monthly_rent",
            "area_sqft",
            "bedrooms",
            "bathrooms",
            "status",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "building_name",
            "created_at",
            "updated_at",
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        request = self.context.get("request")

        if request and request.user.is_authenticated:
            self.fields["floor"].queryset = Floor.objects.filter(
                building__landlord=request.user
            )

    def create(self, validated_data):

        return create_unit(
            user=self.context["request"].user,
            **validated_data,
        )