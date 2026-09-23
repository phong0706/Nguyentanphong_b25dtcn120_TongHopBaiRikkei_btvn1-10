from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api import deps
from app.core.exceptions import NotFoundException, ConflictException
from app.core.response import success_response
from app.crud import category as crud_category
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse

router = APIRouter()

@router.get("", summary="Get all categories")
def read_categories(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
):
    categories = crud_category.get_categories(db, skip=skip, limit=limit)
    data = [CategoryResponse.model_validate(c).model_dump() for c in categories]
    return success_response(data=data, message="Categories retrieved successfully")

@router.get("/{category_id}", summary="Get category by ID")
def read_category(
    category_id: int,
    db: Session = Depends(deps.get_db)
):
    category = crud_category.get_category(db, category_id=category_id)
    if not category:
        raise NotFoundException(
            message=f"Category with ID {category_id} not found",
            error_code="CATEGORY_NOT_FOUND"
        )
    data = CategoryResponse.model_validate(category).model_dump()
    return success_response(data=data, message="Category retrieved successfully")

@router.post("", summary="Create a new category (Admin only)")
def create_category(
    *,
    db: Session = Depends(deps.get_db),
    category_in: CategoryCreate,
    current_admin: deps.User = Depends(deps.get_current_active_admin)
):
    # Check if category slug already exists
    existing = crud_category.get_category_by_slug(db, slug=category_in.slug)
    if existing:
        raise ConflictException(
            message="Category slug already exists",
            error_code="SLUG_ALREADY_EXISTS"
        )
    
    new_category = crud_category.create_category(db, category_in=category_in)
    data = CategoryResponse.model_validate(new_category).model_dump()
    return success_response(data=data, message="Category created successfully", status_code=201)

@router.put("/{category_id}", summary="Update an existing category (Admin only)")
def update_category(
    *,
    db: Session = Depends(deps.get_db),
    category_id: int,
    category_in: CategoryUpdate,
    current_admin: deps.User = Depends(deps.get_current_active_admin)
):
    category = crud_category.get_category(db, category_id=category_id)
    if not category:
        raise NotFoundException(
            message=f"Category with ID {category_id} not found",
            error_code="CATEGORY_NOT_FOUND"
        )
        
    if category_in.slug:
        existing = crud_category.get_category_by_slug(db, slug=category_in.slug)
        if existing and existing.id != category_id:
            raise ConflictException(
                message="Category slug already exists",
                error_code="SLUG_ALREADY_EXISTS"
            )
            
    updated_category = crud_category.update_category(db, db_category=category, category_in=category_in)
    data = CategoryResponse.model_validate(updated_category).model_dump()
    return success_response(data=data, message="Category updated successfully")

@router.delete("/{category_id}", summary="Delete a category (Admin only)")
def delete_category(
    *,
    db: Session = Depends(deps.get_db),
    category_id: int,
    current_admin: deps.User = Depends(deps.get_current_active_admin)
):
    category = crud_category.get_category(db, category_id=category_id)
    if not category:
        raise NotFoundException(
            message=f"Category with ID {category_id} not found",
            error_code="CATEGORY_NOT_FOUND"
        )
    crud_category.delete_category(db, category_id=category_id)
    return success_response(message="Category deleted successfully")
