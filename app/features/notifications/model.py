from datetime import datetime

from sqlalchemy import Boolean, ForeignKey, Integer, Unicode, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import NotificationType
from app.database.base_model import BaseModel


class Notification(BaseModel):
    __tablename__ = "notifications"

# ---------------- Columns ----------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        Unicode(255),
        nullable=False,
    )

    message: Mapped[str] = mapped_column(
        Unicode(1000),
        nullable=False,
    )

    notification_type: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=NotificationType.SYSTEM,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    read_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    link: Mapped[str | None] = mapped_column(
        Unicode(500),
        nullable=True,
    )

# ---------------- Relationships ----------------

    user = relationship(
        "User",
        back_populates="notifications",
    )
    