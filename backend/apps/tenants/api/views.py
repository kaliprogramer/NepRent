
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter

from ...commons.permission import IsLandlord

from ..selectors import get_tenants_for_user

from ..services import (
    create_tenant,
    update_tenant,
    archive_tenant,
)

from .serializers import TenantSerializer


class TenantViewSet(viewsets.ModelViewSet):

    serializer_class = TenantSerializer

    permission_classes = [
        IsLandlord,
    ]

    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        "first_name",
        "last_name",
        "email",
        "phone",
    ]

    ordering_fields = [
        "first_name",
        "created_at",
        "updated_at",
    ]

    ordering = [
        "-created_at",
    ]

    def get_queryset(self):

        return get_tenants_for_user(
            user=self.request.user,
        )

    def perform_create(self, serializer):

        serializer.instance = create_tenant(
            landlord=self.request.user,
            validated_data=serializer.validated_data,
        )

    def perform_update(self, serializer):

        serializer.instance = update_tenant(
            tenant=serializer.instance,
            landlord=self.request.user,
            validated_data=serializer.validated_data,
        )

    def perform_destroy(self, instance):

        archive_tenant(
            tenant=instance,
            landlord=self.request.user,
        )
