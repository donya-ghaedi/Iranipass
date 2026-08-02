from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, Response, status
from sqlalchemy import select
from app.core.config import settings
from app.core.security import (create_access_token,create_refresh_token,verify_password,hash_refresh_token,)
from app.features.auth.models.refresh_token import RefreshToken
from app.features.auth.schema import (LoginPasswordRequest,RegisterRequest,)
from app.features.roles.models.role import Role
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
        data: LoginPasswordRequest,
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

        access_token = create_access_token(
            {
                "sub": str(user.id),
                "role": user.role_id,
            }
        )

        refresh_token = create_refresh_token(
            {
                "sub": str(user.id),
            }
        )

        refresh = RefreshToken(
            user_id=user.id,
            token_hash=hash_refresh_token(refresh_token),
            expires_at=datetime.now(timezone.utc)
            + timedelta(
                days=settings.REFRESH_TOKEN_EXPIRE_DAYS,
            ),
        )

        self.db.add(refresh)
        self.db.commit()

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

        response.set_cookie(
            key="refresh_token",
            value=refresh_token,
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        )

        return {
            "message": "Login successful.",
        }

    # ==========================================================
    # Login By OTP
    # ==========================================================

    def request_otp(
        self,
        phone_number: str,
    ):
        raise NotImplementedError

    def verify_otp(
        self,
    ):
        raise NotImplementedError

    # ==========================================================
    # Refresh Token
    # ==========================================================

    def refresh_access_token(
        self,
    ):
        raise NotImplementedError

    # ==========================================================
    # Logout
    # ==========================================================

    def logout(
        self,
    ):
        raise NotImplementedError

    # ==========================================================
    # Forgot Password
    # ==========================================================

    def forgot_password(
        self,
    ):
        raise NotImplementedError

    def reset_password(
        self,
    ):
        raise NotImplementedError