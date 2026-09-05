from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

ServiceFieldType = Literal["text", "string", "password", "number", "email", "phone", "textarea", "boolean", "date"]


class ServiceFieldCreate(BaseModel):
    parent_id: int | None = Field(default=None, gt=0)
    title: str = Field(min_length=1, max_length=255)
    field_type: ServiceFieldType
    user_id: int | None = Field(default=None, gt=0)
    model_config = ConfigDict(extra="forbid")


class ServiceFieldUpdate(BaseModel):
    parent_id: int | None = Field(default=None, gt=0)
    title: str | None = Field(default=None, min_length=1, max_length=255)
    field_type: ServiceFieldType | None = None
    user_id: int | None = Field(default=None, gt=0)
    is_active: bool | None = None
    model_config = ConfigDict(extra="forbid")


class ServiceFieldResponse(BaseModel):
    id: int
    service_id: int
    parent_id: int | None
    title: str
    field_type: str
    user_id: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
