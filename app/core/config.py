from typing import Literal

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
   
    DB_SERVER: str
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    DB_DRIVER: str
    DB_TRUST_CERTIFICATE: str
    DB_TRUSTED_CONNECTION: bool = False
  
    SECRET_KEY: str
    ALGORITHM: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int

    APP_ENV: Literal["development", "test", "production"] = "development"
    COOKIE_SECURE: bool = False
    COOKIE_SAMESITE: Literal["lax", "strict", "none"] = "lax"
    COOKIE_DOMAIN: str | None = None
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    SMS_API_KEY: str | None = None #هروقت سیستم پیامکی اضافه شد مقادیر آن
    SMS_SENDER: str | None = None # در فایل .env اضافه شود و مقدار none حذف شود

    OTP_EXPIRE_SECONDS: int    #تایم بر حسب سرویس ارائه دهنده تغییر داده شود
    OTP_DELETE_AFTER_DAYS: int   #برای سبک سازی دیتابیس بعد از هفت روز پاکسازی otp های از کار افتاده
    OTP_MAX_TRIES: int
    OTP_LENGTH: int

    MIN_PASSWORD_LENGTH: int = 8
    MAX_PASSWORD_LENGTH: int = 72

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

    @model_validator(mode="after")
    def validate_security_settings(self):
        if self.COOKIE_SAMESITE == "none" and not self.COOKIE_SECURE:
            raise ValueError("SameSite=None requires COOKIE_SECURE=true")

        if self.APP_ENV == "production":
            if not self.COOKIE_SECURE:
                raise ValueError("Production requires COOKIE_SECURE=true")
            if len(self.SECRET_KEY) < 32:
                raise ValueError("Production SECRET_KEY must be at least 32 characters")

        return self

    @property
    def DATABASE_URL(self) -> str:
        if self.DB_TRUSTED_CONNECTION:
            return (
                f"mssql+pyodbc://@{self.DB_SERVER}/{self.DB_NAME}"
                f"?driver={self.DB_DRIVER.replace(' ', '+')}"
                "&Trusted_Connection=yes"
                f"&TrustServerCertificate={self.DB_TRUST_CERTIFICATE}"
            )

        return (
            f"mssql+pyodbc://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_SERVER}/{self.DB_NAME}"
            f"?driver={self.DB_DRIVER.replace(' ', '+')}"
            f"&TrustServerCertificate={self.DB_TRUST_CERTIFICATE}"
        )


settings = Settings()
