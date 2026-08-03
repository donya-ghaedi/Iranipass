from sqlalchemy import Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class Role(BaseModel):
    __tablename__ = "roles"

# ---------------- Columns ----------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    role_name: Mapped[str] = mapped_column(
        Unicode(50),
        nullable=False,
        unique=True
    )

# ---------------- Relationships ----------------
    users = relationship(
        "User",
        back_populates="role",
    )

    permission_roles = relationship(
        "PermissionRole",
        back_populates="role",
    )
