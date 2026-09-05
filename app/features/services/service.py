from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.features.categories.repository import CategoryRepository
from app.features.services.models import Service
from app.features.services.repository import ServiceRepository
from app.features.services.schema import ServiceCreate, ServiceUpdate


class ServiceService:
    def __init__(self, repository: ServiceRepository):
        self.repository = repository
        self.category_repository = CategoryRepository(repository.db)

    def require_service(self, service_id: int) -> Service:
        item = self.repository.get_by_id(service_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Service not found.")
        return item

    def list_services(self, *, page: int, limit: int, name: str | None,
                      category_id: int | None, is_active: bool | None) -> dict:
        items, total = self.repository.get_all(page=page, limit=limit, name=name,
                                               category_id=category_id, is_active=is_active)
        return {"items": items, "total": total, "page": page, "limit": limit}

    def create_service(self, data: ServiceCreate) -> Service:
        self._validate_category(data.category_id)
        return self._save(Service(**data.model_dump()))

    def update_service(self, service: Service, data: ServiceUpdate) -> Service:
        values = data.model_dump(exclude_unset=True)
        if "category_id" in values:
            self._validate_category(values["category_id"])
        for field, value in values.items():
            setattr(service, field, value)
        return self._save(service)

    def delete_service(self, service: Service) -> Service:
        service.is_active = False
        return self.repository.update(service)

    def _validate_category(self, category_id: int) -> None:
        category = self.category_repository.get_by_id(category_id)
        if category is None or not category.is_active:
            raise HTTPException(status_code=422, detail="Category is unavailable.")

    def _save(self, service: Service) -> Service:
        try:
            return self.repository.create(service) if service.id is None else self.repository.update(service)
        except IntegrityError as exc:
            self.repository.db.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="Service name already exists.") from exc
