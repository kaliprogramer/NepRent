from django.db import transaction
from django.core.exceptions import PermissionDenied

from .models import Building, Floor, Unit


@transaction.atomic
def create_building(*, landlord, **data) -> Building:

    return Building.objects.create(
        landlord=landlord,
        **data,
    )


@transaction.atomic
def create_floor(*, user, building, **data) -> Floor:

    if building.landlord_id != user.id:
        raise PermissionDenied(
            "You cannot add floors to this building."
        )

    return Floor.objects.create(
        building=building,
        **data,
    )


@transaction.atomic
def create_unit(*, user, floor, **data) -> Unit:

    if floor.building.landlord_id != user.id:
        raise PermissionDenied(
            "You cannot add units to this floor."
        )

    return Unit.objects.create(
        floor=floor,
        **data,
    )


@transaction.atomic
def delete_building(*, user, building):

    if building.landlord_id != user.id:
        raise PermissionDenied(
            "You cannot delete this building."
        )

    building.delete()


@transaction.atomic
def delete_floor(*, user, floor):

    if floor.building.landlord_id != user.id:
        raise PermissionDenied(
            "You cannot delete this floor."
        )

    floor.delete()


@transaction.atomic
def delete_unit(*, user, unit):

    if unit.floor.building.landlord_id != user.id:
        raise PermissionDenied(
            "You cannot delete this unit."
        )

    unit.delete()