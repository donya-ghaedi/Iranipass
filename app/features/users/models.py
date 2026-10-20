from sqlalchemy import ForeignKey, String, Unicode
from sqlalchemy.orm import Mapped, mapped_column,  relationship
from app.database.base_model import BaseModel

class User(BaseModel):
    __tablename__ = "users"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    first_name: Mapped[str|None] = mapped_column(
        Unicode(100),
        nullable=True,
    )

    last_name: Mapped[str|None] = mapped_column(
        Unicode(100),
        nullable=True,
    )

    phone_number: Mapped[str] = mapped_column(
        String(15),
        unique=True,
        nullable=False,
    )

    email: Mapped[str | None] = mapped_column(
        Unicode(255),
        nullable=True,
    )

    password_hash: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        nullable=False,
    )

# ---------------- Relationships ----------------
    role = relationship(
        "Role",
        back_populates="users",
    )

    orders = relationship(
        "Order",
        back_populates="user",
        )


    refresh_tokens = relationship(
        "RefreshToken",
        back_populates="user",
    )

    tickets = relationship(
        "Ticket",
        back_populates="user",
    )

    ticket_messages = relationship(
        "TicketMessage",
        back_populates="user",
    )

    sms_messages = relationship(
        "Sms",
        back_populates="user",
    )

    logs = relationship(
        "Log",
        back_populates="user",
    )

    uploaded_files = relationship(
        "File",
        back_populates="creator",
    )  #بعدا با جدول service_field مقایسه شود
    
    service_fields = relationship(
        "ServiceField",
        back_populates="user",
    )

    notifications = relationship(
        "Notification",
        back_populates="user",
    )
