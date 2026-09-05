from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.features.categories.models import Category


class CategoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: int) -> Category | None:
        return self.db.scalar(select(Category).where(Category.id == category_id))

    def get_all(self, *, page: int, limit: int, name: str | None,
                is_active: bool | None) -> tuple[list[Category], int]:
        filters = []
        if name:
            filters.append(Category.category_name.contains(name))
        if is_active is not None:
            filters.append(Category.is_active == is_active)
        total = self.db.scalar(select(func.count(Category.id)).where(*filters)) or 0
        items = self.db.scalars(
            select(Category).where(*filters).order_by(Category.id)
            .offset((page - 1) * limit).limit(limit)
        ).all()
        return list(items), total

    def create(self, category: Category) -> Category:
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def update(self, category: Category) -> Category:
        self.db.commit()
        self.db.refresh(category)
        return category
