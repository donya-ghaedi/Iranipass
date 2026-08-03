from sqlalchemy import ForeignKey, Unicode, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class Service(BaseModel):
    __tablename__ = "services"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"),
        nullable=False,
    )

    service_name: Mapped[str] = mapped_column(
        Unicode(150),
        unique=True,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        UnicodeText(),
        nullable=True,
    )

    # بخش توضیحات میتواند حذف بشود اما میتواند هم مفید باشد

# ---------------- Relationships ----------------

    category = relationship(
        "Category",
        back_populates="services",
    )

    plans = relationship(
        "Plan",
        back_populates="service",
    )

    service_fields = relationship(
        "ServiceField",
        back_populates="service",
    )

    order_items = relationship(
        "OrderItem",
        back_populates="service",
    )