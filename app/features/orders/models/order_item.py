from sqlalchemy import ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel
from app.core.enums import OrderItemStatus

class OrderItem(BaseModel):
    __tablename__ = "order_items"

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

    plans_id:Mapped[int] = mapped_column(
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
    )

    total_price: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=OrderItemStatus.PENDING,
    )

    description: Mapped[str | None] = mapped_column(
        Unicode(100),
        nullable=True,
    )