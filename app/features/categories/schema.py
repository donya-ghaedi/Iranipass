from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CategoryCreate(BaseModel):
    category_name: str = Field(min_length=1, max_length=100)
    parent_id: int | None = Field(default=None, gt=0)
    model_config = ConfigDict(extra="forbid")


class CategoryUpdate(BaseModel):
    category_name: str | None = Field(default=None, min_length=1, max_length=100)
    parent_id: int | None = Field(default=None, gt=0)
    is_active: bool | None = None
    model_config = ConfigDict(extra="forbid")


class CategoryResponse(BaseModel):
    id: int
    category_name: str
    parent_id: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class CategoryListResponse(BaseModel):
    items: list[CategoryResponse]
    total: int
    page: int
    limit: int
