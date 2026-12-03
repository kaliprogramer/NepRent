from django.contrib import admin

from .models import Tenant


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "full_name",
        "landlord",
        "email",
        "phone",
        "is_archived",
        "created_at",
    ]

    list_filter = [
        "is_archived",
        "created_at",
    ]

    search_fields = [
        "first_name",
        "last_name",
        "email",
        "phone",
        "landlord__email",
    ]

    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
    ]

    ordering = [
        "-created_at",
    ]

    list_per_page = 25