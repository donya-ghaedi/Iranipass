from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
)


# Base
# =================================================

class UserBase(BaseModel):

    first_name: str | None = Field(
        default=None,
        max_length=100,
        description="نام کاربر",
    )

    last_name: str | None = Field(
        default=None,
        max_length=100,
        description="نام خانوادگی کاربر",
    )

    email: EmailStr | None = Field(
        default=None,
        description="ایمیل کاربر",
    )


# Register
# =================================================

class UserCreate(UserBase):

    phone_number: str = Field(
        min_length=11,
        max_length=11,
        description="شماره موبایل",
        examples=["09123456789"],
        pattern=r"^09\d{9}$",
    )

    password: str | None = Field(
        default=None,
        min_length=8,
        max_length=72,
        description="اختیاری - اگر کاربر بخواهد رمز عبور تعیین کند",
    )

    """ @field_validator("password")
    @classmethod
    def validate_user_password(cls, value):

        if value is None:
            return value

        return validate_password(value)

 """
    
# Update Profile
# ==============================================

class UserUpdate(BaseModel):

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
        extra="forbid",
    )


# Response
# ==============================================

class UserResponse(UserBase):

    id: int

    phone_number: str

    role_id: int

    is_active: bool

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )


# List Response
# ==============================================

class UserListResponse(BaseModel):

    items: list[UserResponse]

    total: int

    page: int

    limit: int


class UserRoleUpdate(BaseModel):
    role_id: int = Field(gt=0)

    model_config = ConfigDict(extra="forbid")


class UserStatusUpdate(BaseModel):
    is_active: bool

    model_config = ConfigDict(extra="forbid")
