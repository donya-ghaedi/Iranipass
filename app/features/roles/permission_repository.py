from sqlalchemy import exists, select
from sqlalchemy.orm import Session

from app.features.roles.models.permision import Permission
from app.features.roles.models.permision_role import PermissionRole


class PermissionRepository:
    def __init__(self, db: Session):
        self.db = db

    def role_has_permission(self, role_id: int, permission_name: str) -> bool:
        stmt = select(
            exists().where(
                PermissionRole.role_id == role_id,
                PermissionRole.is_active.is_(True),
                Permission.id == PermissionRole.permission_id,
                Permission.permission_name == permission_name,
                Permission.is_active.is_(True),
            )
        )
        return bool(self.db.scalar(stmt))
