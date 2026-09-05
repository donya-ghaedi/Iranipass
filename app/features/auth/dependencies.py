import secrets
from collections.abc import Callable

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.features.auth.service import AuthService
from app.core.security import verify_token
from app.features.users.models import User
from app.features.users.repository import UserRepository
from app.features.roles.permission_repository import PermissionRepository
from app.features.roles.permissions import Permissions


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
    if (
        user is None
        or not user.is_active
        or user.role is None
        or not user.role.is_active
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User is unavailable.",
        )
    return user


# Explicit alias for routers that want to communicate intent more clearly.
get_authenticated_user = get_current_user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role.role_name != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required.",
        )
    return current_user


def require_permission(permission_name: str) -> Callable[..., User]:
    if permission_name not in Permissions.ALL:
        raise ValueError(f"Unknown application permission: {permission_name}")

    def permission_dependency(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> User:
        # Admin is deliberately a superuser. Permission rows are therefore not
        # required for the Admin role to access administrative endpoints.
        if current_user.role.role_name == "Admin":
            return current_user
        if PermissionRepository(db).role_has_permission(
            current_user.role_id, permission_name
        ):
            return current_user
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Permission required: {permission_name}",
        )

    return permission_dependency


def require_admin_or_permission(permission_name: str) -> Callable[..., User]:
    return require_permission(permission_name)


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
