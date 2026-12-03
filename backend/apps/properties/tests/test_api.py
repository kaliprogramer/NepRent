from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from apps.properties.models import Building

User = get_user_model()


class PropertyAPITests(APITestCase):

    def setUp(self):

        self.landlord = User.objects.create_user(
            email="landlord1@example.com",
            password="StrongPassword123",
            role="landlord",
        )

        self.other_landlord = User.objects.create_user(
            email="landlord2@example.com",
            password="StrongPassword123",
            role="landlord",
        )

        self.tenant = User.objects.create_user(
            email="tenant1@example.com",
            password="StrongPassword123",
            role="tenant",
        )

        self.building = Building.objects.create(
            landlord=self.landlord,
            name="My Building",
            address="Kathmandu",
            city="Kathmandu",
        )

    def test_landlord_can_list_own_buildings(self):

        self.client.force_authenticate(
            user=self.landlord
        )

        response = self.client.get(
            "/api/v1/properties/buildings/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.assertEqual(
            response.data["results"][0]["id"],
            str(self.building.id),
        )

    def test_landlord_cannot_access_other_building(self):

        self.client.force_authenticate(
            user=self.other_landlord
        )

        response = self.client.get(
            f"/api/v1/properties/buildings/{self.building.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_tenant_cannot_access_properties_api(self):

        self.client.force_authenticate(
            user=self.tenant
        )

        response = self.client.get(
            "/api/v1/properties/buildings/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )

    def test_landlord_cannot_change_building_owner(self):

        self.client.force_authenticate(
            user=self.landlord
        )

        response = self.client.patch(
            f"/api/v1/properties/buildings/{self.building.id}/",
            {
                "landlord": str(self.other_landlord.id),
                "name": "Updated Building",
            },
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        self.building.refresh_from_db()

        self.assertEqual(
            self.building.landlord_id,
            self.landlord.id,
        )