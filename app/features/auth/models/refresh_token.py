from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel


class RefreshToken(BaseModel):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    token_hash: Mapped[str] = mapped_column(
        Unicode(255),  #الگوریتم که مشخص شد میتونیم اینو کاهش بدیم مقدارش رو
        unique=True,
        nullable=False,
    )

    expire_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    is_revoked: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )