import secrets

from fastapi import HTTPException, Request, Response, status
from sqlalchemy import select
from app.core.config import settings
from app.core.security import (
    create_access_token,
    verify_password,
)
from app.features.auth.schema import (
    ChangePasswordRequest,
    LoginWithOtpRequest,
    LoginWithPasswordRequest,
    RegisterRequest,
    SendOtpRequest,
)
from app.features.roles.models.role import Role
from app.features.sms.repository import SmsRepository
from app.features.sms.service import SmsService
from app.features.users.models import User
from app.features.users.repository import UserRepository
from app.features.users.service import UserService

class AuthService:

    def __init__(
        self,
        db,
    ):
        self.db = db

        user_repository = UserRepository(db)

        self.user_service = UserService(
            user_repository,
        )
        self.sms_service = SmsService(SmsRepository(db))

    @staticmethod
    def _validate_csrf(
        request: Request,
        csrf_token: str | None,
    ) -> None:
        cookie_token = request.cookies.get("csrf_token")
        if (
            not cookie_token
            or not csrf_token
            or not secrets.compare_digest(cookie_token, csrf_token)
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="CSRF validation failed.",
            )

    @staticmethod
    def _set_auth_cookies(
        response: Response,
        access_token: str,
    ) -> None:
        csrf_token = secrets.token_urlsafe(32)
        common = {
            "secure": settings.COOKIE_SECURE,
            "samesite": settings.COOKIE_SAMESITE,
            "domain": settings.COOKIE_DOMAIN,
        }
        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            path="/",
            max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            **common,
        )
        response.set_cookie(
            key="csrf_token",
            value=csrf_token,
            httponly=False,
            path="/",
            max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            **common,
        )
        # Expose the double-submit token to API clients. The matching cookie is
        # still required, so knowing this value alone cannot authenticate a user.
        response.headers["X-CSRF-Token"] = csrf_token

    @staticmethod
    def _clear_auth_cookies(response: Response) -> None:
        common = {
            "domain": settings.COOKIE_DOMAIN,
            "samesite": settings.COOKIE_SAMESITE,
            "secure": settings.COOKIE_SECURE,
        }
        response.delete_cookie("access_token", path="/", **common)
        response.delete_cookie("refresh_token", path="/auth", **common)
        response.delete_cookie("csrf_token", path="/", **common)

    # ==========================================================
    # Register
    # ==========================================================

    def register(
        self,
        data: RegisterRequest,
    ) -> User:

        default_role = self.db.scalar(
            select(Role).where(
                Role.role_name == "User",
            )
        )

        if default_role is None:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Default role not found.",
            )

        return self.user_service.create_user(
            data=data,
            role_id=default_role.id,
        )

    # ==========================================================
    # Login By Password
    # ==========================================================

    def login_with_password(
        self,
        data: LoginWithPasswordRequest,
        response: Response,
    ) -> dict:

        user = self.user_service.get_by_phone(
            data.phone_number,
        )

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid phone number or password.",
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User is inactive.",
            )

        if user.password_hash is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password login is not enabled for this account.",
            )

        if not verify_password(
            data.password,
            user.password_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid phone number or password.",
            )

        self._issue_auth_token(user, response)

        return {
            "message": "Login successful.",
            "user": user,
        }

    def _issue_auth_token(self, user: User, response: Response) -> None:
        access_token = create_access_token(
            {
                "sub": str(user.id),
                "role": user.role_id,
            }
        )

        self._set_auth_cookies(
            response=response,
            access_token=access_token,
        )

    # ==========================================================
    # Login By OTP
    # ==========================================================

    def request_login_otp(self, data: SendOtpRequest) -> dict:
        user = self.user_service.get_by_phone(data.phone_number)
        if user is None or not user.is_active:
            # Keep the response indistinguishable to prevent account enumeration.
            return {"message": "OTP sent."}

        self.sms_service.request_login_otp(user.phone_number, user.id)
        return {"message": "OTP sent."}

    def verify_login_otp(
        self,
        data: LoginWithOtpRequest,
        response: Response,
    ) -> dict:
        user = self.user_service.get_by_phone(data.phone_number)
        if user is None or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired OTP.",
            )

        if not self.sms_service.verify_login_otp(data.phone_number, data.otp_code):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired OTP.",
            )

        self._issue_auth_token(user, response)
        return {
            "message": "Login successful.",
            "user": user,
        }

    # ==========================================================
    # Change Password
    # ==========================================================

    def change_password(
        self,
        user: User,
        data: ChangePasswordRequest,
        request: Request,
        csrf_token: str | None,
    ) -> dict:
        self._validate_csrf(request, csrf_token)
        self.user_service.update_password(user, data.new_password)
        return {"message": "Password changed successfully."}

    # Logout
    # ==========================================================

    def logout(
        self,
        request: Request,
        response: Response,
        csrf_token: str | None,
    ) -> dict:
        self._validate_csrf(request, csrf_token)
        self._clear_auth_cookies(response)
        return {"message": "Logout successful."}
