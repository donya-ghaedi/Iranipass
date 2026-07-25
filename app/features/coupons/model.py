from datetime import datetime
from sqlalchemy import DateTime, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.enums import DiscountType
from app.database.base_model import BaseModel


class Coupon(BaseModel):
    __tablename__ = "coupons"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    code: Mapped[str] = mapped_column(
        Unicode(100),
        unique=True,
        nullable=False,
    )

    discount_type: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=DiscountType.FIXED,
    )

    discount_value: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    minimum_order_amount: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    maximum_discount_amount: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    usage_limit: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    used_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    start_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    expire_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Unicode(255),
        nullable=True,
    )  #اگر بلا استفاده بود حذف شود

    #is_public: Mapped[bool] = mapped_column(
    #    default=True,
    #    nullable=False,) #اگر بعدا کد تخفیفی داشتیم که برای کاربر خاصی بود

# ---------------- Relationships ----------------

    orders = relationship(
        "Order",
        back_populates="coupon",
    )