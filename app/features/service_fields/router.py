from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.features.auth.dependencies import require_admin, require_csrf
from app.features.service_fields.repository import ServiceFieldRepository
from app.features.service_fields.schems import ServiceFieldCreate, ServiceFieldResponse, ServiceFieldUpdate
from app.features.service_fields.service import ServiceFieldService

router = APIRouter(prefix="/services/{service_id}/fields", tags=["Service Fields"])


def get_service_field_service(db: Session = Depends(get_db)) -> ServiceFieldService:
    return ServiceFieldService(ServiceFieldRepository(db))


@router.get("", response_model=list[ServiceFieldResponse])
def list_service_fields(service_id: int,
                        service: ServiceFieldService = Depends(get_service_field_service)):
    return service.list_fields(service_id)


@router.post("", response_model=ServiceFieldResponse, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_admin), Depends(require_csrf)])
def create_service_field(service_id: int, data: ServiceFieldCreate,
                         service: ServiceFieldService = Depends(get_service_field_service)):
    return service.create_field(service_id, data)


@router.patch("/{field_id}", response_model=ServiceFieldResponse,
              dependencies=[Depends(require_admin), Depends(require_csrf)])
def update_service_field(service_id: int, field_id: int, data: ServiceFieldUpdate,
                         service: ServiceFieldService = Depends(get_service_field_service)):
    return service.update_field(service.require_field(field_id, service_id), data)


@router.delete("/{field_id}", response_model=ServiceFieldResponse,
               dependencies=[Depends(require_admin), Depends(require_csrf)])
def delete_service_field(service_id: int, field_id: int,
                         service: ServiceFieldService = Depends(get_service_field_service)):
    return service.delete_field(service.require_field(field_id, service_id))
