from sqlalchemy import JSON, ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel
from app.core.enums import OrderItemStatus

class OrderItem(BaseModel):
    __tablename__ = "order_items"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
        nullable=False,
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=False,
    )

    plan_id:Mapped[int] = mapped_column(
        ForeignKey("plans.id"),
        nullable=False , 
        
    )


    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
    )

    unit_price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    ) #قیمت واقعی محصول در لحظه خرید

    total_price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    ) # از کاربر دیافت نمیشود خودمون باید محاسبه کنیم

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=OrderItemStatus.PENDING,
    )

    description: Mapped[str | None] = mapped_column(
        Unicode(100),
        nullable=True,
    )

    # Values submitted for this service's field definitions at purchase time.
    service_field_values: Mapped[dict[str, str] | None] = mapped_column(JSON, nullable=True)

# ---------------- Relationships ----------------

    
    order = relationship(
        "Order",
        back_populates="order_items",
    )

    service = relationship(
        "Service",
        back_populates="order_items",
    )

    plan = relationship(
        "Plan",
        back_populates="order_items",
    )

    reminders = relationship(
        "Reminder",
        back_populates="order_item",
        cascade="all, delete-orphan",
    ) #cascade برسی شود که ایا نیاز است یا نه؟
