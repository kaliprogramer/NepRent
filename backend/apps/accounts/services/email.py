from django.conf import settings
from django.core import signing
from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes




VERIFICATION_SALT = "neprent.email.verification"
PASSWORD_RESET_SALT = "neprent.password.reset"


def generate_token(user, salt):
    return signing.dumps({
        "user_id": str(user.pk),
        "email": user.email,
    }, salt=salt)


def verify_token(token, salt, max_age):
    return signing.loads(
        token,
        salt=salt,
        max_age=max_age,
    )


def send_verification_email(user):
    token = generate_token(user, VERIFICATION_SALT)

    verification_url = (
        f"{settings.FRONTEND_URL}/verify-email"
        f"?token={token}"
    )

    send_mail(
        subject="Verify your NepRent account",
        message=(
            f"Hello {user.email},\n\n"
            f"Verify your account using this link:\n"
            f"{verification_url}\n\n"
            "This link expires in 24 hours."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )




def send_password_reset_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))

    token = default_token_generator.make_token(user)

    reset_url = (
        f"{settings.FRONTEND_URL}/reset-password"
        f"?uid={uid}&token={token}"
    )

    send_mail(
        subject="Reset your NepRent password",
        message=(
            f"Reset your password using this link:\n"
            f"{reset_url}\n\n"
            "This link expires according to Django's "
            "PASSWORD_RESET_TIMEOUT setting."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
