from sqlalchemy import Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel

class Category(BaseModel):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    category_name: Mapped[str] = mapped_column(
        Unicode(100),
        unique=True,
        nullable=False,
    )
