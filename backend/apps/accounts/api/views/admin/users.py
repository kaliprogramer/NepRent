from .serializers import UserAdminSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAdminUser
from ....models import User


class UserAdminViewSet(ModelViewSet):

    serializer_class = UserAdminSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        return (
            User.objects
            .exclude(id=self.request.user.id)
            .select_related(
                "landlord_profile",
                "tenant_profile",
            )
            .order_by("-created_at")
        )