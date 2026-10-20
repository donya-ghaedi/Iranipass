from sqlalchemy import select
from sqlalchemy.orm import Session

from app.features.roles.models.role import Role


class RoleRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, role_id: int) -> Role | None:
        return self.db.scalar(select(Role).where(Role.id == role_id))

    def get_by_name(self, role_name: str) -> Role | None:
        return self.db.scalar(select(Role).where(Role.role_name == role_name))

    def get_allowed_roles(self) -> list[Role]:
        return list(
            self.db.scalars(
                select(Role)
                .where(Role.role_name.in_(("User", "Admin")))
                .order_by(Role.id)
            ).all()
        )
