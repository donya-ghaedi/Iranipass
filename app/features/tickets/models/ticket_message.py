from sqlalchemy import Boolean, ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class TicketMessage(BaseModel):
    __tablename__ = "ticket_messages"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    ticket_id: Mapped[int] = mapped_column(
        ForeignKey("tickets.id"),
        nullable=False,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        )

    message: Mapped[str] = mapped_column(
        Unicode(1000),
        nullable=False,
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

# ---------------- Relationships ----------------

    ticket = relationship(
        "Ticket",
        back_populates="messages",
    )

    user = relationship(
        "User",
        back_populates="ticket_messages",
    )
