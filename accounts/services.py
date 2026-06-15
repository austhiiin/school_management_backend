import secrets
import string

from django.core.mail import send_mail
from django.conf import settings

from .tokens import generate_verification_token


def generate_temp_password(length=12):
    """
    Generate a random, secure temporary password.
    """
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def provision_teacher(username, email, first_name="", last_name=""):
    """
    Creates a new CustomUser with is_teacher=True, sets a random
    temporary password, and emails the user a setup link containing
    a signed verification token.

    Returns the created user instance.
    """
    from .models import CustomUser  # local import avoids circular import issues

    temp_password = generate_temp_password()

    user = CustomUser.objects.create_user(
        username=username,
        email=email,
        password=temp_password,
        first_name=first_name,
        last_name=last_name,
        is_teacher=True,
    )

    # Generate a signed, time-limited token tied to this user's email
    token = generate_verification_token(email)

    # Build the setup link the teacher will click to set their own password
    setup_link = f"{settings.FRONTEND_URL}/setup-account?token={token}"

    send_mail(
        subject="Welcome to the School Management System - Set Up Your Account",
        message=(
            f"Hello {first_name or username},\n\n"
            f"An account has been created for you as a teacher.\n\n"
            f"Your temporary password is: {temp_password}\n\n"
            f"Please click the link below to set up your account and "
            f"choose a new password:\n{setup_link}\n\n"
            f"This link will expire in 24 hours."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )

    return user