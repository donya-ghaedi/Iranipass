from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.features.services.models import Service


class ServiceRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, service_id: int) -> Service | None:
        return self.db.scalar(select(Service).where(Service.id == service_id))

    def get_all(self, *, page: int, limit: int, name: str | None,
                category_id: int | None, is_active: bool | None) -> tuple[list[Service], int]:
        filters = []
        if name:
            filters.append(Service.service_name.contains(name))
        if category_id is not None:
            filters.append(Service.category_id == category_id)
        if is_active is not None:
            filters.append(Service.is_active == is_active)
        total = self.db.scalar(select(func.count(Service.id)).where(*filters)) or 0
        items = self.db.scalars(select(Service).where(*filters).order_by(Service.id)
                                .offset((page - 1) * limit).limit(limit)).all()
        return list(items), total

    def create(self, service: Service) -> Service:
        self.db.add(service)
        self.db.commit()
        self.db.refresh(service)
        return service

    def update(self, service: Service) -> Service:
        self.db.commit()
        self.db.refresh(service)
        return service
