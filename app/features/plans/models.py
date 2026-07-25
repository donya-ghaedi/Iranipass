from sqlalchemy import ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class Plan(BaseModel):
    __tablename__ = "plans"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=False,
    )

    plan_name: Mapped[str] = mapped_column(
        Unicode(100),
        nullable=False,
    )

    duration_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

# ---------------- Relationships ----------------

    service = relationship(
        "Service",
        back_populates="plans",
    )

    order_items = relationship(
        "OrderItem",
        back_populates="plan",
    )
