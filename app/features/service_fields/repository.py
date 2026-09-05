from sqlalchemy import select
from sqlalchemy.orm import Session

from app.features.service_fields.models import ServiceField


class ServiceFieldRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, field_id: int) -> ServiceField | None:
        return self.db.scalar(select(ServiceField).where(ServiceField.id == field_id))

    def get_by_service(self, service_id: int, *, is_active: bool | None = True) -> list[ServiceField]:
        filters = [ServiceField.service_id == service_id]
        if is_active is not None:
            filters.append(ServiceField.is_active == is_active)
        return list(self.db.scalars(select(ServiceField).where(*filters)
                                    .order_by(ServiceField.id)).all())

    def create(self, field: ServiceField) -> ServiceField:
        self.db.add(field)
        self.db.commit()
        self.db.refresh(field)
        return field

    def update(self, field: ServiceField) -> ServiceField:
        self.db.commit()
        self.db.refresh(field)
        return field
