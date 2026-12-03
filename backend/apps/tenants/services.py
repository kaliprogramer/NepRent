from django.core.exceptions import PermissionDenied

from .models import Tenant


def validate_landlord(landlord):
    """
    Ensure the operation is performed by a landlord.
    """

    if not landlord or not landlord.is_authenticated:
        raise PermissionDenied(
            "Authentication is required."
        )

    if landlord.role != "landlord":
        raise PermissionDenied(
            "Only landlords can manage tenants."
        )


def create_tenant(
    *,
    landlord,
    validated_data,
):
    """
    Create a tenant owned by the authenticated landlord.
    """

    validate_landlord(landlord)

    return Tenant.objects.create(
        landlord=landlord,
        **validated_data,
    )


def update_tenant(
    *,
    tenant,
    landlord,
    validated_data,
):
    """
    Update tenant information without changing ownership.
    """

    validate_landlord(landlord)

    if tenant.landlord_id != landlord.id:
        raise PermissionDenied(
            "You cannot modify another landlord's tenant."
        )

    for field, value in validated_data.items():
        setattr(
            tenant,
            field,
            value,
        )

    if validated_data:
        tenant.save(
            update_fields=[
                *validated_data.keys(),
                "updated_at",
            ]
        )

    return tenant


def archive_tenant(
    *,
    tenant,
    landlord,
):
    """
    Soft-delete a tenant instead of permanently deleting it.
    """

    validate_landlord(landlord)

    if tenant.landlord_id != landlord.id:
        raise PermissionDenied(
            "You cannot archive another landlord's tenant."
        )

    if not tenant.is_archived:
        tenant.is_archived = True

        tenant.save(
            update_fields=[
                "is_archived",
                "updated_at",
            ]
        )

    return tenant