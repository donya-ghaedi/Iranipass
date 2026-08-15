from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import OtpPurpose, SmsType
from app.features.sms.models import Sms


class SmsRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, sms: Sms) -> Sms:
        self.db.add(sms)
        self.db.commit()
        self.db.refresh(sms)
        return sms

    def get_latest_login_otp(self, phone_number: str) -> Sms | None:
        stmt = (
            select(Sms)
            .where(
                Sms.phone_number == phone_number,
                Sms.sms_type == SmsType.OTP,
                Sms.purpose == OtpPurpose.LOGIN,
                Sms.is_used == False,  # noqa: E712 - SQL expression
            )
            .order_by(Sms.created_at.desc())
        )
        return self.db.scalar(stmt)

    def save(self, sms: Sms) -> Sms:
        self.db.commit()
        self.db.refresh(sms)
        return sms
