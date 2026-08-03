from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class PermissionRole(BaseModel):
    __tablename__ = "permission_roles"

# ---------------- Columns ----------------

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        primary_key=True,
    )

    permission_id: Mapped[int] = mapped_column(
        ForeignKey("permissions.id"),
        primary_key=True,
    )

# ---------------- Relationships ----------------
    
    role = relationship(
        "Role",
        back_populates="permission_roles",
    )

    permission = relationship(
        "Permission",
        back_populates="permission_roles",
    )