from sqlalchemy import ForeignKey, Integer, Unicode, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column , relationship
from app.database.base_model import BaseModel
from app.core.enums import OrderStatus

class Order(BaseModel):
    __tablename__ = "orders"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    coupon_id: Mapped[int | None] = mapped_column(
        ForeignKey("coupons.id"),
        nullable=True,
    )

    total_amount: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
    Integer,
    nullable=False,
    default=OrderStatus.CART,
    )

    description: Mapped[str | None] = mapped_column(
        UnicodeText(),
        nullable=True,
    )

# ---------------- Relationships ----------------
    user = relationship(
        "User",
        back_populates="orders",
    )

    coupon = relationship(
        "Coupon",
        back_populates="orders",
    )

    order_items = relationship(
        "OrderItem",
        back_populates="order",
    )

    payments = relationship(
        "PaymentHistory",
        back_populates="order",
    )