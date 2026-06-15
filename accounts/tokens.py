from django.core import signing
from django.core.signing import BadSignature, SignatureExpired


# Salt namespaces this signer so tokens generated here can't be reused
# for other parts of the app that might also use signing.
SALT = "accounts.email_verification"

# How long a verification link stays valid, in seconds.
# 86400 seconds = 24 hours.
TOKEN_EXPIRY_SECONDS = 60 * 60 * 24


def generate_verification_token(user_email):
    """
    Generate a signed, time-stamped token for the given email address.
    This token can be safely placed in a URL sent to the user.
    """
    signer = signing.TimestampSigner(salt=SALT)
    return signer.sign(user_email)


def verify_token(token, max_age=TOKEN_EXPIRY_SECONDS):
    """
    Verify a token and return the original email address if valid.

    Returns a tuple: (email_or_None, error_message_or_None)
    - On success: (email, None)
    - On failure: (None, "expired" | "invalid")
    """
    signer = signing.TimestampSigner(salt=SALT)

    try:
        email = signer.unsign(token, max_age=max_age)
        return email, None
    except SignatureExpired:
        return None, "expired"
    except BadSignature:
        return None, "invalid"