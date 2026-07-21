from sqlalchemy import ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel


class ServiceField(BaseModel):
    __tablename__ = "service_fields"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=False,
    )

    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("service_fields.id"),
        nullable=True,
    )

    title: Mapped[str] = mapped_column(
        Unicode(255),
        nullable=False,
    )

    field_type: Mapped[str] = mapped_column(
        Unicode(100),
        nullable=False,
    )

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
    )