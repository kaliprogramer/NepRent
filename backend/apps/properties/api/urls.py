from rest_framework.routers import DefaultRouter

from .views import (
    BuildingViewSet,
    FloorViewSet,
    UnitViewSet,
)

router = DefaultRouter()

router.register(
    "buildings",
    BuildingViewSet,
    basename="buildings",
)

router.register(
    "floors",
    FloorViewSet,
    basename="floors",
)

router.register(
    "units",
    UnitViewSet,
    basename="units",
)

urlpatterns = router.urls