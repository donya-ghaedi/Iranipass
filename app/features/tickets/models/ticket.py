from sqlalchemy import ForeignKey, Integer, Unicode
from sqlalchemy.orm import Mapped, mapped_column,relationship
from app.core.enums import TicketPriority, TicketStatus
from app.database.base_model import BaseModel


class Ticket(BaseModel):
    __tablename__ = "tickets"

# ---------------- Columns ----------------

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        Unicode(255),
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=TicketStatus.OPEN,
    )

    priority: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=TicketPriority.NORMAL,
    )


# ---------------- Relationships ----------------

    user = relationship(
        "User",
        back_populates="tickets",
    )

    messages = relationship(
        "TicketMessage",
        back_populates="ticket",
        cascade="all, delete-orphan",
    )