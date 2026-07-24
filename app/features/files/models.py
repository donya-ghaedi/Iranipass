from sqlalchemy import BigInteger, ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel


class File(BaseModel):
    __tablename__ = "files"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    file_name: Mapped[str] = mapped_column(
        Unicode(255),
        nullable=False,
    )

    original_name: Mapped[str] = mapped_column(
        Unicode(255),
        nullable=False,
    )

    file_path: Mapped[str] = mapped_column(
        Unicode(500),
        nullable=False,
    )

    file_extension: Mapped[str] = mapped_column(
        Unicode(20),
        nullable=False,
    )

    mime_type: Mapped[str] = mapped_column(
        Unicode(100),
        nullable=False,
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    entity_type: Mapped[str] = mapped_column(
        Unicode(100),
        nullable=False,
    )

    entity_id: Mapped[int] = mapped_column(
        nullable=False,
    )

    created_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
    )

# ---------------- Relationships ----------------

    creator = relationship(
        "User",
        back_populates="uploaded_files",
    )  #فایل هایی که فقط توسط کاربر آپلود شده

    