from fastapi import HTTPException

from app.features.service_fields.models import ServiceField
from app.features.service_fields.repository import ServiceFieldRepository
from app.features.service_fields.schems import ServiceFieldCreate, ServiceFieldUpdate
from app.features.services.repository import ServiceRepository


class ServiceFieldService:
    def __init__(self, repository: ServiceFieldRepository):
        self.repository = repository
        self.service_repository = ServiceRepository(repository.db)

    def require_field(self, field_id: int, service_id: int | None = None) -> ServiceField:
        field = self.repository.get_by_id(field_id)
        if field is None or (service_id is not None and field.service_id != service_id):
            raise HTTPException(status_code=404, detail="Service field not found.")
        return field

    def list_fields(self, service_id: int) -> list[ServiceField]:
        service = self.service_repository.get_by_id(service_id)
        if service is None or not service.is_active:
            raise HTTPException(status_code=404, detail="Service not found.")
        return self.repository.get_by_service(service_id)

    def create_field(self, service_id: int, data: ServiceFieldCreate) -> ServiceField:
        self._require_active_service(service_id)
        self._validate_parent(data.parent_id, service_id)
        return self.repository.create(ServiceField(service_id=service_id, **data.model_dump()))

    def update_field(self, field: ServiceField, data: ServiceFieldUpdate) -> ServiceField:
        values = data.model_dump(exclude_unset=True)
        if "parent_id" in values:
            self._validate_parent(values["parent_id"], field.service_id, field.id)
        for key, value in values.items():
            setattr(field, key, value)
        return self.repository.update(field)

    def delete_field(self, field: ServiceField) -> ServiceField:
        field.is_active = False
        return self.repository.update(field)

    def _require_active_service(self, service_id: int) -> None:
        service = self.service_repository.get_by_id(service_id)
        if service is None or not service.is_active:
            raise HTTPException(status_code=422, detail="Service is unavailable.")

    def _validate_parent(self, parent_id: int | None, service_id: int, field_id: int | None = None) -> None:
        if parent_id is None:
            return
        parent = self.require_field(parent_id, service_id)
        if not parent.is_active:
            raise HTTPException(status_code=422, detail="Parent service field is inactive.")
        if parent.id == field_id:
            raise HTTPException(status_code=422, detail="A service field cannot be its own parent.")
