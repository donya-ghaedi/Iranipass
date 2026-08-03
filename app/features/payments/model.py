from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, Unicode 
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.enums import PaymentStatus ,  PaymentMethod
from app.database.base_model import BaseModel


class PaymentHistory(BaseModel):
    __tablename__ = "payment_history"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
        nullable=False,
    )

    amount: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=PaymentStatus.PENDING,
    )

    payment_method: Mapped[int] = mapped_column(
    Integer,
    nullable=False,
    default=PaymentMethod.ZARINPAL,
    )

    transaction_id: Mapped[str] = mapped_column(    #شناسه داخلی تراکنش در سیستم
        Unicode(150),
        unique=True,
        nullable=False,
    )

    gateway_transaction_id: Mapped[str | None] = mapped_column(    #شناسه درگاه پرداخت
        Unicode(150),
        nullable=True,
    )

    tracking_code: Mapped[str | None] = mapped_column(    #کد رهگیری
        Unicode(150),
        nullable=True,
    ) # مربوط به درگاه پرداخت

    paid_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    description: Mapped[str | None] = mapped_column(
        Unicode(1000),
        nullable=True,
    )


# ---------------- Relationships ----------------

    order = relationship(
        "Order",
        back_populates="payments",
    )

