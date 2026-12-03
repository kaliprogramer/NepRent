from django.test import TestCase
from django.contrib.auth import get_user_model

from ..models import Tenant


User = get_user_model()


class TenantModelTests(TestCase):

    def setUp(self):

        self.landlord = User.objects.create_user(
            email="landlord@example.com",
            password="StrongPassword123",
            role="landlord",
        )

    def test_create_tenant(self):

        tenant = Tenant.objects.create(
            landlord=self.landlord,
            first_name="John",
            last_name="Doe",
            email="john@example.com",
            phone="9800000000",
        )

        self.assertEqual(
            tenant.landlord,
            self.landlord,
        )

        self.assertEqual(
            tenant.first_name,
            "John",
        )

        self.assertFalse(
            tenant.is_archived,
        )

    def test_tenant_full_name(self):

        tenant = Tenant.objects.create(
            landlord=self.landlord,
            first_name="John",
            last_name="Doe",
        )

        self.assertEqual(
            tenant.full_name,
            "John Doe",
        )

    def test_tenant_can_exist_without_user_account(self):

        tenant = Tenant.objects.create(
            landlord=self.landlord,
            first_name="John",
        )

        self.assertIsNone(
            tenant.user,
        )

    def test_tenant_default_archive_status(self):

        tenant = Tenant.objects.create(
            landlord=self.landlord,
            first_name="John",
        )

        self.assertFalse(
            tenant.is_archived,
        )