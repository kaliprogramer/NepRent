from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotFound
from django.shortcuts import get_object_or_404

from ...models import (
    LandlordProfile,
    TenantProfile,
    User,
)

from ..serializers import (
    LandlordProfileSerializer,
    TenantProfileSerializer,
    UserSerializer,
)


class ProfileView(generics.RetrieveUpdateAPIView):

    permission_classes = [IsAuthenticated]

    def is_admin(self):
        user = self.request.user

        return (
            user.is_staff
            or user.is_superuser
            or user.role == "admin"
        )

    def get_serializer_class(self):

        if self.is_admin():
            return UserSerializer

        if self.request.user.role == "landlord":
            return LandlordProfileSerializer

        if self.request.user.role == "tenant":
            return TenantProfileSerializer

        raise NotFound("Profile not found.")

    def get_object(self):

        user = self.request.user

        if self.is_admin():
            return user

        if user.role == "landlord":
            return get_object_or_404(
                LandlordProfile,
                user=user
            )

        if user.role == "tenant":
            return get_object_or_404(
                TenantProfile,
                user=user
            )

        raise NotFound("Profile not found.")