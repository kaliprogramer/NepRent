from .models import Tenant


def get_tenants_for_user(
    *,
    user,
    include_archived=False,
):
    """
    Return tenants belonging to a particular landlord.
    """

    queryset = Tenant.objects.filter(
        landlord=user,
    ).select_related(
        "landlord",
        "user",
    )

    if not include_archived:
        queryset = queryset.filter(
            is_archived=False,
        )

    return queryset


def get_tenant_by_id(
    *,
    user,
    tenant_id,
):
    """
    Retrieve a tenant only if it belongs to the landlord.
    """

    return get_tenants_for_user(
        user=user,
    ).filter(
        id=tenant_id,
    ).first()