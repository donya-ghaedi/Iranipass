from datetime import datetime, timedelta, timezone
import secrets

from app.core.config import settings
from app.core.enums import OtpPurpose, SmsStatus, SmsType
from app.core.security import generate_otp
from app.features.sms.models import Sms
from app.features.sms.repository import SmsRepository


class SmsService:
    def __init__(self, repository: SmsRepository):
        self.repository = repository

    @staticmethod
    def _utcnow() -> datetime:
        return datetime.now(timezone.utc).replace(tzinfo=None)

    def request_login_otp(self, phone_number: str, user_id: int) -> None:
        otp_code = generate_otp(settings.OTP_LENGTH)
        self.repository.create(
            Sms(
                user_id=user_id,
                phone_number=phone_number,
                message=f"Your login code is {otp_code}.",
                sms_type=SmsType.OTP,
                purpose=OtpPurpose.LOGIN,
                otp_code=otp_code,
                expire_time=self._utcnow() + timedelta(seconds=settings.OTP_EXPIRE_SECONDS),
                status=SmsStatus.PENDING,
            )
        )

    def verify_login_otp(self, phone_number: str, otp_code: str) -> bool:
        otp = self.repository.get_latest_login_otp(phone_number)
        if otp is None or otp.expire_time is None or otp.expire_time <= self._utcnow():
            return False
        if otp.try_count >= settings.OTP_MAX_TRIES:
            return False

        otp.try_count += 1
        if not otp.otp_code or not secrets.compare_digest(otp.otp_code, otp_code):
            self.repository.save(otp)
            return False

        otp.is_used = True
        self.repository.save(otp)
        return True
