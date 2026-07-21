from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.core.enums import SmsStatus
from app.database.base_model import BaseModel


class Sms(BaseModel):
    __tablename__ = "sms"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
    )

    mobile: Mapped[str] = mapped_column(
        Unicode(20),
        nullable=False,
    )

    message: Mapped[str] = mapped_column(
        Unicode(1000),
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=SmsStatus.PENDING,
    )

    provider_message_id: Mapped[str | None] = mapped_column(
        Unicode(100),
        nullable=True,
    )

    sent_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )
