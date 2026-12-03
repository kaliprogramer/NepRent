
from django.urls import path

from rest_framework_simplejwt.views import TokenRefreshView

from .views.register import RegisterView
from .views.login import LoginView
from .views.verification import VerifyEmailView
from .views.password import (
    ForgotPasswordView,
    ResetPasswordView,
)
from .views.profile import ProfileView
from .views.logout import LogoutView
from .views.admin.users import UserAdminViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r"admin/users", UserAdminViewSet, basename="admin-users")

urlpatterns = [
    # Registration
    path("register/", RegisterView.as_view(), name="register"),

    # Authentication
    path("login/", LoginView.as_view(), name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("logout/", LogoutView.as_view(), name="logout"),

    #Profile
    path("profile/", ProfileView.as_view(), name="profile"),

    # Email verification
    path(
        "verify-email/",
        VerifyEmailView.as_view(),
        name="verify-email",
    ),

    # Password management
    path(
        "forgot-password/",
        ForgotPasswordView.as_view(),
        name="forgot-password",
    ),
    path(
        "reset-password/",
        ResetPasswordView.as_view(),
        name="reset-password",
    ),

]+ router.urls
