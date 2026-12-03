from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied

from ..models import Tenant

from ..services import (
    create_tenant,
    update_tenant,
    archive_tenant,
)


User = get_user_model()


class TenantServiceTests(TestCase):

    def setUp(self):

        self.landlord = User.objects.create_user(
            email="landlord@example.com",
            password="StrongPassword123",
            role="landlord",
        )

        self.other_landlord = User.objects.create_user(
            email="other@example.com",
            password="StrongPassword123",
            role="landlord",
        )

        self.tenant = create_tenant(
            landlord=self.landlord,
            validated_data={
                "first_name": "John",
                "last_name": "Doe",
            },
        )

    def test_create_tenant(self):

        tenant = create_tenant(
            landlord=self.landlord,
            validated_data={
                "first_name": "Alice",
                "last_name": "Smith",
            },
        )

        self.assertEqual(
            tenant.landlord,
            self.landlord,
        )

    def test_update_tenant(self):

        update_tenant(
            tenant=self.tenant,
            landlord=self.landlord,
            validated_data={
                "first_name": "Updated",
            },
        )

        self.tenant.refresh_from_db()

        self.assertEqual(
            self.tenant.first_name,
            "Updated",
        )

    def test_archive_tenant(self):

        archive_tenant(
            tenant=self.tenant,
            landlord=self.landlord,
        )

        self.tenant.refresh_from_db()

        self.assertTrue(
            self.tenant.is_archived,
        )

    def test_other_landlord_cannot_update_tenant(self):

        with self.assertRaises(PermissionDenied):

            update_tenant(
                tenant=self.tenant,
                landlord=self.other_landlord,
                validated_data={
                    "first_name": "Hacked",
                },
            )

    def test_other_landlord_cannot_archive_tenant(self):

        with self.assertRaises(PermissionDenied):

            archive_tenant(
                tenant=self.tenant,
                landlord=self.other_landlord,
            )

    def test_non_landlord_cannot_create_tenant(self):

        tenant_user = User.objects.create_user(
            email="tenant@example.com",
            password="StrongPassword123",
            role="tenant",
        )

        with self.assertRaises(PermissionDenied):

            create_tenant(
                landlord=tenant_user,
                validated_data={
                    "first_name": "John",
                },
            )