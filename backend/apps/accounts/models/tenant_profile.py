
import uuid

from django.conf import settings
from django.db import models


class TenantProfile(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tenant_profile",
    )

    full_name = models.CharField(max_length=150)

    emergency_contact = models.CharField(
        max_length=20,
        blank=True,
    )

    occupation = models.CharField(
        max_length=100,
        blank=True,
    )

    permanent_address = models.TextField(blank=True)

    identity_document = models.FileField(
        upload_to="tenant_documents/",
        blank=True,
        null=True,
    )
    verified_tenant = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Tenant: {self.full_name}"
