from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
   
    DB_SERVER: str
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    DB_DRIVER: str
    DB_TRUST_CERTIFICATE: str
  
    SECRET_KEY: str
    ALGORITHM: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int

    SMS_API_KEY: str | None = None #هروقت سیستم پیامکی اضافه شد مقادیر آن
    SMS_SENDER: str | None = None # در فایل .env اضافه شود و مقدار none حذف شود

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"mssql+pyodbc://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_SERVER}/{self.DB_NAME}"
            f"?driver={self.DB_DRIVER.replace(' ', '+')}"
            f"&TrustServerCertificate={self.DB_TRUST_CERTIFICATE}"
        )


settings = Settings()