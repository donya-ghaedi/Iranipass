from datetime import datetime, timedelta, timezone
import bcrypt
import secrets
import hashlib
from jose import jwt, JWTError
from app.core.config import settings


# Password
# ============================================================

def hash_password(password: str) -> str:
   
    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(
        password.encode("utf-8"),
        salt
    )

    return hashed.decode("utf-8")


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
   
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

# Refresh Token Hash
# ============================================================

def hash_refresh_token(
    refresh_token: str,
) -> str:

    return hashlib.sha256(
        refresh_token.encode("utf-8")
    ).hexdigest()

# JWT
# ============================================================

def create_access_token(
    data: dict,
    expires_delta: timedelta | None = None,
) -> str:

    payload = data.copy()

    expire = (
        datetime.now(timezone.utc)
        + (
            expires_delta
            if expires_delta
            else timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )
        )
    )

    payload.update(
        {
            "exp": expire,
            "type": "access",
            "jti": secrets.token_urlsafe(16),
        }
    )

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )


def create_refresh_token(
    data: dict,
    expires_delta: timedelta | None = None,
) -> str:

    payload = data.copy()

    expire = (
        datetime.now(timezone.utc)
        + (
            expires_delta
            if expires_delta
            else timedelta(
                days=settings.REFRESH_TOKEN_EXPIRE_DAYS
            )
        )
    )

    payload.update(
        {
            "exp": expire,
            "type": "refresh",
            "jti": secrets.token_urlsafe(16),
        }
    )

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )


def decode_token(token: str) -> dict:

    return jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM],
    )

# Token Type
# ============================================================

def get_token_type(
    token: str,
) -> str | None:

    payload = verify_token(token)

    if payload is None:
        return None

    return payload.get("type")


def is_access_token(
    token: str,
) -> bool:

    return get_token_type(token) == "access"


def is_refresh_token(
    token: str,
) -> bool:

    return get_token_type(token) == "refresh"

# OTP(one time password)
# ============================================================

def generate_otp(
    length: int = 6,
) -> str:
   

    minimum = 10 ** (length - 1)

    maximum = (10 ** length) - 1

    return str(
        secrets.randbelow(
            maximum - minimum + 1
        )
        + minimum
    )


# Random Password
# ============================================================

def generate_random_password(
    length: int = 12,
) -> str:

    alphabet = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789"
        "!@#$%^&*()"
    )

    return "".join(
        secrets.choice(alphabet)
        for _ in range(length)
    )


# JWT Validation
# ============================================================

def verify_token(token: str) -> dict | None:
    
    try:
        payload = decode_token(token)

        return payload

    except JWTError:
        return None
