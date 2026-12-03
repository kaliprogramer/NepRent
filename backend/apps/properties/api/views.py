from django.db.models.deletion import ProtectedError

from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.exceptions import ValidationError

from ..selectors import (
    get_buildings_for_user,
    get_floors_for_user,
    get_units_for_user,
)

from ..services import (
    delete_building,
    delete_floor,
    delete_unit,
)

from ...commons.permission import IsLandlord

from .serializers import (
    BuildingSerializer,
    FloorSerializer,
    UnitSerializer,
)


class BuildingViewSet(viewsets.ModelViewSet):

    serializer_class = BuildingSerializer
    permission_classes = [IsLandlord]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "name",
        "address",
        "city",
        "district",
    ]

    ordering_fields = [
        "name",
        "created_at",
        "updated_at",
    ]

    def get_queryset(self):
        return get_buildings_for_user(
            user=self.request.user
        )

    def perform_destroy(self, instance):
        try:
            delete_building(
                user=self.request.user,
                building=instance,
            )
        except ProtectedError:
            raise ValidationError(
                "This building contains units or other protected records. "
                "Remove or archive those records before deleting it."
            )


class FloorViewSet(viewsets.ModelViewSet):

    serializer_class = FloorSerializer
    permission_classes = [IsLandlord]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "name",
        "building__name",
    ]

    ordering_fields = [
        "floor_number",
        "created_at",
    ]

    def get_queryset(self):
        return get_floors_for_user(
            user=self.request.user
        )

    def perform_destroy(self, instance):
        try:
            delete_floor(
                user=self.request.user,
                floor=instance,
            )
        except ProtectedError:
            raise ValidationError(
                "This floor contains protected units and cannot be deleted."
            )


class UnitViewSet(viewsets.ModelViewSet):

    serializer_class = UnitSerializer
    permission_classes = [IsLandlord]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "unit_number",
        "floor__name",
        "floor__building__name",
    ]

    ordering_fields = [
        "unit_number",
        "monthly_rent",
        "created_at",
    ]

    def get_queryset(self):
        return get_units_for_user(
            user=self.request.user
        )

    def perform_destroy(self, instance):
        try:
            delete_unit(
                user=self.request.user,
                unit=instance,
            )
        except ProtectedError:
            raise ValidationError(
                "This unit has protected records and cannot be deleted."
            )