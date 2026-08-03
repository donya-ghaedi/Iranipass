from sqlalchemy import Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class Permission(BaseModel):
    __tablename__ = "permissions"

 # ---------------- Columns ----------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    permission_name: Mapped[str] = mapped_column(
        Unicode(100),
        unique=True,
        nullable=False
    )

# ---------------- Relationships ----------------

    permission_roles = relationship(
        "PermissionRole",
        back_populates="permission",
    )