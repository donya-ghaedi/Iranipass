from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.features.categories.models import Category
from app.features.categories.repository import CategoryRepository
from app.features.categories.schema import CategoryCreate, CategoryUpdate


class CategoryService:
    def __init__(self, repository: CategoryRepository):
        self.repository = repository

    def require_category(self, category_id: int) -> Category:
        category = self.repository.get_by_id(category_id)
        if category is None:
            raise HTTPException(status_code=404, detail="Category not found.")
        return category

    def list_categories(self, *, page: int, limit: int, name: str | None,
                        is_active: bool | None) -> dict:
        items, total = self.repository.get_all(page=page, limit=limit, name=name,
                                               is_active=is_active)
        return {"items": items, "total": total, "page": page, "limit": limit}

    def create_category(self, data: CategoryCreate) -> Category:
        self._validate_parent(data.parent_id)
        return self._save(Category(**data.model_dump()))

    def update_category(self, category: Category, data: CategoryUpdate) -> Category:
        values = data.model_dump(exclude_unset=True)
        if "parent_id" in values:
            self._validate_parent(values["parent_id"], category.id)
        for field, value in values.items():
            setattr(category, field, value)
        return self._save(category)

    def delete_category(self, category: Category) -> Category:
        category.is_active = False
        return self.repository.update(category)

    def _validate_parent(self, parent_id: int | None, category_id: int | None = None) -> None:
        if parent_id is None:
            return
        if parent_id == category_id:
            raise HTTPException(status_code=422, detail="A category cannot be its own parent.")
        ancestor = self.require_category(parent_id)
        if not ancestor.is_active:
            raise HTTPException(status_code=422, detail="Parent category is inactive.")
        while ancestor.parent_id is not None:
            if ancestor.parent_id == category_id:
                raise HTTPException(status_code=422, detail="Category parent would create a cycle.")
            ancestor = self.require_category(ancestor.parent_id)

    def _save(self, category: Category) -> Category:
        try:
            return self.repository.create(category) if category.id is None else self.repository.update(category)
        except IntegrityError as exc:
            self.repository.db.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="Category name already exists.") from exc
