import secrets

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.features.auth.service import AuthService
from app.core.security import verify_token
from app.features.users.models import User
from app.features.users.repository import UserRepository


def get_auth_service(
    db: Session = Depends(get_db),
) -> AuthService:

    return AuthService(db)


def get_current_user(
    request: Request,
    db: Session = Depends(get_db),
) -> User:
    token = request.cookies.get("access_token")
    payload = verify_token(token) if token else None

    if payload is None or payload.get("type") != "access" or not payload.get("sub"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required.",
        )

    try:
        user_id = int(payload["sub"])
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token.",
        )

    user = UserRepository(db).get_by_id(user_id)
    if user is None or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User is unavailable.",
        )
    return user


def require_csrf(
    request: Request,
    _current_user: User = Depends(get_current_user),
) -> None:
    cookie_token = request.cookies.get("csrf_token")
    header_token = request.headers.get("X-CSRF-Token")
    if (
        not cookie_token
        or not header_token
        or not secrets.compare_digest(cookie_token, header_token)
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="CSRF validation failed.",
        )
