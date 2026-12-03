
from django.core import signing
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import AnonRateThrottle

from ...models import User
from ...services.email import (
    VERIFICATION_SALT,
    verify_token,
)


class VerifyEmailView(APIView):

    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = [AnonRateThrottle]

    def post(self, request):

        token = request.data.get("token")

        if not token:
            return Response(
                {"error": "Verification token is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            payload = verify_token(
                token,
                VERIFICATION_SALT,
                max_age=86400,
            )

            user = User.objects.get(
                pk=payload["user_id"],
                email=payload["email"],
            )

        except (
            signing.BadSignature,
            signing.SignatureExpired,
            User.DoesNotExist,
            KeyError,
            TypeError,
            ValueError,
        ):
            return Response(
                {"error": "Invalid or expired verification link."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if user.is_verified:
            return Response({
                "message": "Email is already verified."
            })

        user.is_verified = True
        user.save(update_fields=["is_verified"])

        return Response({
            "message": "Email verified successfully."
        })
