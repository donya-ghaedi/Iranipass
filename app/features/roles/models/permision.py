from sqlalchemy import Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel


class Permission(BaseModel):
    __tablename__ = "permissions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    permission_name: Mapped[str] = mapped_column(
        Unicode(100),
        unique=True,
        nullable=False
    )