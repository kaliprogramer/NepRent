
import uuid

from django.conf import settings
from django.db import models
from django.db.models import Q


class UnitType(models.TextChoices):
    ROOM = "room", "Room"
    APARTMENT = "apartment", "Apartment"
    SHOP = "shop", "Shop"
    OFFICE = "office", "Office"
    PARKING = "parking", "Parking"
    OTHER = "other", "Other"


class UnitStatus(models.TextChoices):
    AVAILABLE = "available", "Available"
    OCCUPIED = "occupied", "Occupied"
    MAINTENANCE = "maintenance", "Maintenance"
    UNAVAILABLE = "unavailable", "Unavailable"


class Building(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    landlord = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="buildings",
    )

    name = models.CharField(
        max_length=150,
    )

    description = models.TextField(
        blank=True,
    )

    address = models.CharField(
        max_length=255,
    )

    city = models.CharField(
        max_length=100,
    )

    district = models.CharField(
        max_length=100,
        blank=True,
    )

    province = models.CharField(
        max_length=100,
        blank=True,
    )

    country = models.CharField(
        max_length=100,
        default="Nepal",
    )

    postal_code = models.CharField(
        max_length=20,
        blank=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["landlord", "is_active"]),
            models.Index(fields=["city"]),
        ]

    def __str__(self):
        return f"{self.name} - {self.city}"


class Floor(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    building = models.ForeignKey(
        Building,
        on_delete=models.CASCADE,
        related_name="floors",
    )

    floor_number = models.IntegerField()

    name = models.CharField(
        max_length=100,
        blank=True,
    )

    description = models.TextField(
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["floor_number"]

        constraints = [
            models.UniqueConstraint(
                fields=["building", "floor_number"],
                name="unique_floor_per_building",
            ),
        ]

    def __str__(self):
        return f"{self.building.name} - Floor {self.floor_number}"


class Unit(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    floor = models.ForeignKey(
        Floor,
        on_delete=models.PROTECT,
        related_name="units",
    )

    unit_number = models.CharField(
        max_length=50,
    )

    unit_type = models.CharField(
        max_length=20,
        choices=UnitType.choices,
        default=UnitType.ROOM,
    )

    description = models.TextField(
        blank=True,
    )

    monthly_rent = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    area_sqft = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )

    bedrooms = models.PositiveSmallIntegerField(
        default=0,
    )

    bathrooms = models.PositiveSmallIntegerField(
        default=0,
    )

    status = models.CharField(
        max_length=20,
        choices=UnitStatus.choices,
        default=UnitStatus.AVAILABLE,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["unit_number"]

        constraints = [
            models.UniqueConstraint(
                fields=["floor", "unit_number"],
                name="unique_unit_per_floor",
            ),
            models.CheckConstraint(
                condition=Q(monthly_rent__gte=0),
                name="unit_rent_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(area_sqft__isnull=True) | Q(area_sqft__gt=0),
                name="unit_area_positive",
            ),
        ]

        indexes = [
            models.Index(fields=["floor", "status"]),
            models.Index(fields=["status", "is_active"]),
        ]

    def __str__(self):
        return f"{self.floor} - Unit {self.unit_number}"
