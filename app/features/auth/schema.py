from pydantic import BaseModel, EmailStr, Field, ConfigDict


# Register
# =========================================

class RegisterRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
        description="شماره موبایل"
    )

    password: str | None = Field(
        default=None,
        min_length=8,
        max_length=72,
        description="اختیاری - اگر کاربر بخواهد با رمز عبور نیز وارد شود."
    )

    first_name: str | None = Field(
        default=None,
        max_length=100,
    )

    last_name: str | None = Field(
        default=None,
        max_length=100,
    )

    email: EmailStr | None = None

    model_config = ConfigDict(
        extra="forbid"
    )


# Login With Password
# ===================================

class LoginWithPasswordRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
    )

    password: str = Field(
        min_length=8,
        max_length=72,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# Send OTP
# =========================================

class SendOtpRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# Login With OTP
# ======================================================

class LoginWithOtpRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
    )

    otp_code: str = Field(
        min_length=6,
        max_length=6,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# Forgot Password
# ==============================================

class ForgotPasswordRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# Reset Password
# ==============================================

class ResetPasswordRequest(BaseModel):
    phone_number: str = Field(
        min_length=11,
        max_length=11,
    )

    otp_code: str = Field(
        min_length=6,
        max_length=6,
    )

    new_password: str = Field(
        min_length=8,
        max_length=72,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# Change Password
# ==============================================

class ChangePasswordRequest(BaseModel):
    current_password: str = Field(
        min_length=8,
        max_length=72,
    )

    new_password: str = Field(
        min_length=8,
        max_length=72,
    )

    model_config = ConfigDict(
        extra="forbid"
    )


# ==========================================================
# Refresh Token
# ==========================================================

class RefreshTokenRequest(BaseModel):
    """
    فعلاً خالی است.

    چون Refresh Token از HttpOnly Cookie خوانده می‌شود
    و هیچ چیزی از Body دریافت نمی‌کنیم.
    """
    pass


# ==========================================================
# Message Response
# ==========================================================

class MessageResponse(BaseModel):
    message: str


# ==========================================================
# Auth Response
# ==========================================================

class AuthResponse(BaseModel):
    message: str