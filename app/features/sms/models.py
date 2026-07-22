from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.core.enums import SmsStatus , OtpPurpose , SmsType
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

    phone_number: Mapped[str] = mapped_column(
        Unicode(20),
        nullable=False,
        index=True,
    )

    message: Mapped[str] = mapped_column(
        Unicode(1000),
        nullable=False,
    )

    sms_type: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=SmsType.NORMAL,
    )

    purpose: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    otp_code: Mapped[str | None] = mapped_column(
        Unicode(6),
        nullable=True,
    )

    expire_time: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    is_used: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    used_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    try_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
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