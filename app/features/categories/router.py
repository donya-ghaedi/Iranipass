from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.features.auth.dependencies import require_admin, require_csrf
from app.features.categories.repository import CategoryRepository
from app.features.categories.schema import (
    CategoryCreate,
    CategoryListResponse,
    CategoryResponse,
    CategoryUpdate,
)
from app.features.categories.service import CategoryService


router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


def get_category_service(
    db: Session = Depends(get_db),
) -> CategoryService:
    return CategoryService(CategoryRepository(db))


# ------------------------------------------------------------------
# Public Endpoints
# ------------------------------------------------------------------


@router.get(
    "",
    response_model=CategoryListResponse,
)
def list_categories(
    page: Annotated[int, Query(ge=1)] = 1,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    name: Annotated[str | None, Query(max_length=100)] = None,
    category_service: CategoryService = Depends(get_category_service),
) -> CategoryListResponse:
    return category_service.list_categories(
        page=page,
        limit=limit,
        name=name,
        is_active=True,
    )


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
)
def get_category(
    category_id: int,
    category_service: CategoryService = Depends(get_category_service),
) -> CategoryResponse:
    category = category_service.require_category(category_id)

    if not category.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found.",
        )

    return category


# ------------------------------------------------------------------
# Admin Endpoints
# ------------------------------------------------------------------


@router.post(
    "",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[
        Depends(require_admin),
        Depends(require_csrf),
    ],
)
def create_category(
    data: CategoryCreate,
    category_service: CategoryService = Depends(get_category_service),
) -> CategoryResponse:
    return category_service.create_category(data)


@router.patch(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[
        Depends(require_admin),
        Depends(require_csrf),
    ],
)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    category_service: CategoryService = Depends(get_category_service),
) -> CategoryResponse:
    category = category_service.require_category(category_id)

    return category_service.update_category(
        category,
        data,
    )


@router.delete(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[
        Depends(require_admin),
        Depends(require_csrf),
    ],
)
def delete_category(
    category_id: int,
    category_service: CategoryService = Depends(get_category_service),
) -> CategoryResponse:
    category = category_service.require_category(category_id)

    return category_service.delete_category(category)