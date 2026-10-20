from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ServiceCreate(BaseModel):
    category_id: int = Field(gt=0)
    service_name: str = Field(min_length=1, max_length=150)
    description: str | None = None
    model_config = ConfigDict(extra="forbid")


class ServiceUpdate(BaseModel):
    category_id: int | None = Field(default=None, gt=0)
    service_name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    is_active: bool | None = None
    model_config = ConfigDict(extra="forbid")


class ServiceResponse(BaseModel):
    id: int
    category_id: int
    service_name: str
    description: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ServiceListResponse(BaseModel):
    items: list[ServiceResponse]
    total: int
    page: int
    limit: int
