from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.features.auth.dependencies import (
    get_current_user,
    require_admin_or_permission,
    require_csrf,
)
from app.features.roles.permissions import Permissions
from app.features.users.dependencies import get_user_service
from app.features.users.models import User
from app.features.users.schema import (
    UserCreate,
    UserListResponse,
    UserResponse,
    UserRoleUpdate,
    UserStatusUpdate,
    UserUpdate,
)
from app.features.users.service import UserService


router = APIRouter(prefix="/users", tags=["Users"])

can_view_users = require_admin_or_permission(Permissions.USERS_VIEW)
can_manage_users = require_admin_or_permission(Permissions.USERS_MANAGE)
can_change_role = require_admin_or_permission(Permissions.USERS_CHANGE_ROLE)
can_change_status = require_admin_or_permission(Permissions.USERS_CHANGE_STATUS)


@router.get("/profile", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.patch(
    "/profile",
    response_model=UserResponse,
    dependencies=[Depends(require_csrf)],
)
def update_profile(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    return service.update_profile(current_user, data)


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_csrf)],
)
def create_user(
    data: UserCreate,
    _authorized: User = Depends(can_manage_users),
    service: UserService = Depends(get_user_service),
):
    return service.create_admin_managed_user(data)


@router.get("", response_model=UserListResponse)
def list_users(
    page: Annotated[int, Query(ge=1)] = 1,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    phone: Annotated[str | None, Query(max_length=11, pattern=r"^\d+$")] = None,
    is_active: bool | None = True,
    _authorized: User = Depends(can_view_users),
    service: UserService = Depends(get_user_service),
):
    return service.list_users(
        page=page, limit=limit, phone=phone, is_active=is_active
    )


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    _authorized: User = Depends(can_view_users),
    service: UserService = Depends(get_user_service),
):
    return service.require_user(user_id)


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_csrf)],
)
def update_user(
    user_id: int,
    data: UserUpdate,
    _authorized: User = Depends(can_manage_users),
    service: UserService = Depends(get_user_service),
):
    return service.update_profile(service.require_user(user_id), data)


@router.patch(
    "/{user_id}/role",
    response_model=UserResponse,
    dependencies=[Depends(require_csrf)],
)
def update_user_role(
    user_id: int,
    data: UserRoleUpdate,
    _authorized: User = Depends(can_change_role),
    service: UserService = Depends(get_user_service),
):
    return service.update_role(service.require_user(user_id), data.role_id)


@router.patch(
    "/{user_id}/status",
    response_model=UserResponse,
    dependencies=[Depends(require_csrf)],
)
def update_user_status(
    user_id: int,
    data: UserStatusUpdate,
    _authorized: User = Depends(can_change_status),
    service: UserService = Depends(get_user_service),
):
    return service.set_active(service.require_user(user_id), data.is_active)
