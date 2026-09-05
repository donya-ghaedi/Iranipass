from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.features.auth.dependencies import require_admin, require_csrf
from app.features.services.repository import ServiceRepository
from app.features.services.schema import ServiceCreate, ServiceListResponse, ServiceResponse, ServiceUpdate
from app.features.services.service import ServiceService

router = APIRouter(prefix="/services", tags=["Services"])


def get_service_service(db: Session = Depends(get_db)) -> ServiceService:
    return ServiceService(ServiceRepository(db))


@router.get("", response_model=ServiceListResponse)
def list_services(page: Annotated[int, Query(ge=1)] = 1,
                  limit: Annotated[int, Query(ge=1, le=100)] = 20,
                  name: Annotated[str | None, Query(max_length=150)] = None,
                  category_id: Annotated[int | None, Query(gt=0)] = None,
                  service: ServiceService = Depends(get_service_service)):
    return service.list_services(page=page, limit=limit, name=name,
                                 category_id=category_id, is_active=True)


@router.get("/{service_id}", response_model=ServiceResponse)
def get_service(service_id: int, service: ServiceService = Depends(get_service_service)):
    item = service.require_service(service_id)
    if not item.is_active:
        raise HTTPException(status_code=404, detail="Service not found.")
    return item


@router.post("", response_model=ServiceResponse, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_admin), Depends(require_csrf)])
def create_service(data: ServiceCreate, service: ServiceService = Depends(get_service_service)):
    return service.create_service(data)


@router.patch("/{service_id}", response_model=ServiceResponse,
              dependencies=[Depends(require_admin), Depends(require_csrf)])
def update_service(service_id: int, data: ServiceUpdate,
                   service: ServiceService = Depends(get_service_service)):
    return service.update_service(service.require_service(service_id), data)


@router.delete("/{service_id}", response_model=ServiceResponse,
               dependencies=[Depends(require_admin), Depends(require_csrf)])
def delete_service(service_id: int, service: ServiceService = Depends(get_service_service)):
    return service.delete_service(service.require_service(service_id))