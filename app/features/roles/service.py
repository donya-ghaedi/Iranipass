from fastapi import HTTPException, status

from app.features.roles.models.role import Role
from app.features.roles.repository import RoleRepository


ALLOWED_ROLE_NAMES = frozenset({"User", "Admin"})


class RoleService:
    def __init__(self, repository: RoleRepository):
        self.repository = repository

    def get_assignable_role(self, role_id: int) -> Role:
        role = self.repository.get_by_id(role_id)
        if role is None or not role.is_active or role.role_name not in ALLOWED_ROLE_NAMES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role must be an active User or Admin role.",
            )
        return role

    def get_default_user_role(self) -> Role:
        role = self.repository.get_by_name("User")
        if role is None or not role.is_active:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Default User role is not configured.",
            )
        return role
