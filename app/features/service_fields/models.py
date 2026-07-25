from sqlalchemy import ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class ServiceField(BaseModel):
    __tablename__ = "service_fields"

# ---------------- Columns ----------------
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

# ---------------- Relationships ----------------

    service = relationship(
        "Service",
        back_populates="service_fields",
    )


    user = relationship(
        "User",
        back_populates="service_fields",
    )


#  parent = relationship(
#      "ServiceField",
#      remote_side="ServiceField.id",
#      back_populates="children",)

#children = relationship(
#   "ServiceField",
#   back_populates="parent",)
