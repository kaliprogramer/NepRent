from django.test import TestCase
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status

from ..models import Tenant


User = get_user_model()


class TenantAPITests(APITestCase):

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

        self.tenant_user = User.objects.create_user(
            email="tenant@example.com",
            password="StrongPassword123",
            role="tenant",
        )

        self.tenant = Tenant.objects.create(
            landlord=self.landlord,
            first_name="John",
            last_name="Doe",
            email="john@example.com",
            phone="9800000000",
        )

        self.url = "/api/v1/tenants/"

    def test_landlord_can_list_own_tenants(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.get(
            self.url,
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        results = (
            response.data["results"]
            if isinstance(response.data, dict)
            else response.data
        )

        self.assertEqual(
            len(results),
            1,
        )

        self.assertEqual(
            results[0]["id"],
            str(self.tenant.id),
        )

    def test_landlord_can_create_tenant(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.post(
            self.url,
            {
                "first_name": "Alice",
                "last_name": "Smith",
                "email": "alice@example.com",
                "phone": "9811111111",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        tenant = Tenant.objects.get(
            id=response.data["id"],
        )

        self.assertEqual(
            tenant.landlord,
            self.landlord,
        )

    def test_landlord_can_view_own_tenant(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.get(
            f"{self.url}{self.tenant.id}/",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

    def test_landlord_cannot_view_other_landlord_tenant(self):

        self.client.force_authenticate(
            user=self.other_landlord,
        )

        response = self.client.get(
            f"{self.url}{self.tenant.id}/",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_tenant_cannot_access_tenant_management_api(self):

        self.client.force_authenticate(
            user=self.tenant_user,
        )

        response = self.client.get(
            self.url,
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_landlord_can_update_tenant(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.patch(
            f"{self.url}{self.tenant.id}/",
            {
                "first_name": "Updated",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.tenant.refresh_from_db()

        self.assertEqual(
            self.tenant.first_name,
            "Updated",
        )

    def test_landlord_cannot_change_tenant_owner(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.patch(
            f"{self.url}{self.tenant.id}/",
            {
                "first_name": "Updated",
                "landlord": str(self.other_landlord.id),
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.tenant.refresh_from_db()

        self.assertEqual(
            self.tenant.landlord_id,
            self.landlord.id,
        )

    def test_landlord_can_archive_tenant(self):

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.delete(
            f"{self.url}{self.tenant.id}/",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT,
        )

        self.tenant.refresh_from_db()

        self.assertTrue(
            self.tenant.is_archived,
        )

    def test_archived_tenant_is_not_visible(self):

        self.tenant.is_archived = True

        self.tenant.save()

        self.client.force_authenticate(
            user=self.landlord,
        )

        response = self.client.get(
            f"{self.url}{self.tenant.id}/",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_other_landlord_cannot_update_tenant(self):

        self.client.force_authenticate(
            user=self.other_landlord,
        )

        response = self.client.patch(
            f"{self.url}{self.tenant.id}/",
            {
                "first_name": "Hacked",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_other_landlord_cannot_delete_tenant(self):

        self.client.force_authenticate(
            user=self.other_landlord,
        )

        response = self.client.delete(
            f"{self.url}{self.tenant.id}/",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )