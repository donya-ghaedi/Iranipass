from sqlalchemy import Unicode
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base_model import BaseModel

class Category(BaseModel):
    __tablename__ = "categories"

# ---------------- Columns ----------------
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    category_name: Mapped[str] = mapped_column(
        Unicode(100),
        unique=True,
        nullable=False,
    )

# ---------------- Relationships ----------------
    services = relationship(
        "Service",
        back_populates="category",
    )