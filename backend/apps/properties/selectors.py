from django.db.models import QuerySet

from .models import Building, Floor, Unit


def get_buildings_for_user(*, user) -> QuerySet:
    return (
        Building.objects
        .filter(landlord=user)
        .select_related("landlord")
        .prefetch_related("floors__units")
    )


def get_building_by_id(*, user, building_id):
    return (
        Building.objects
        .filter(
            landlord=user,
            id=building_id,
        )
        .select_related("landlord")
        .first()
    )


def get_floors_for_user(*, user) -> QuerySet:
    return (
        Floor.objects
        .filter(building__landlord=user)
        .select_related("building", "building__landlord")
        .prefetch_related("units")
    )


def get_units_for_user(*, user) -> QuerySet:
    return (
        Unit.objects
        .filter(floor__building__landlord=user)
        .select_related(
            "floor",
            "floor__building",
            "floor__building__landlord",
        )
    )