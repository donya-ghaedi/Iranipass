from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.enums import ReminderStatus, ReminderType
from app.database.base_model import BaseModel


class Reminder(BaseModel):
    __tablename__ = "reminders"

 # ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    order_item_id: Mapped[int] = mapped_column(
        ForeignKey("order_items.id"),
        nullable=False,
    )

    reminder_type: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=ReminderType.SITE,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=ReminderStatus.PENDING,
    )

    remind_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    sent_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

# ---------------- Relationships ----------------
    order_item = relationship(
        "OrderItem",
        back_populates="reminders",
    )   

