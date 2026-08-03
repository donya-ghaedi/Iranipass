from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class RefreshToken(BaseModel):
    __tablename__ = "refresh_tokens"
    
# ---------------- Columns ----------------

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

    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    ip_address: Mapped[str | None] = mapped_column(
        Unicode(45),
        nullable=True,
    )

# ---------------- Relationships ----------------

    user = relationship(
        "User",
        back_populates="refresh_tokens",
        cascade="all, delete-orphan",
    )