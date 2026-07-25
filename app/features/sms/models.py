from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.enums import SmsStatus , OtpPurpose , SmsType
from app.database.base_model import BaseModel


class Sms(BaseModel):
    __tablename__ = "sms"

# ---------------- Columns ----------------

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

    purpose: Mapped[int| None] = mapped_column(
        Integer,
        nullable=True,
        #default=OtpPurpose.LOGIN,
    )

    otp_code: Mapped[str | None] = mapped_column(
        Unicode(10),
        nullable=True,
    )   # فقط برای پیامک‌های OTP

    expire_time: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    is_used: Mapped[bool] = mapped_column(
        default=False,
        nullable=False,
    )

    #چه تعداد بار یورز تلاش کرده برای زدن رمز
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


#سرویس پیامکی بعد از ارسال پیام کدی در اخیتار ما میذاره برای پیامش؟
    provider_message_id: Mapped[str | None] = mapped_column(
        Unicode(100),
        nullable=True,
    )

    sent_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

# ---------------- Relationships ----------------

    user = relationship(
        "User",
        back_populates="sms_messages",
    )

    