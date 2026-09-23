from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api import deps
from app.core.exceptions import NotFoundException
from app.core.response import success_response
from app.crud import user as crud_user
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter()

@router.get("", summary="List all users (Admin only)")
def read_users(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_admin: deps.User = Depends(deps.get_current_active_admin)
):
    users = crud_user.get_users(db, skip=skip, limit=limit)
    data = [UserResponse.model_validate(u).model_dump() for u in users]
    return success_response(data=data, message="Users retrieved successfully")

@router.put("/{user_id}/role", summary="Change user role (Admin only)")
def change_user_role(
    *,
    db: Session = Depends(deps.get_db),
    user_id: int,
    role: str,  # "user" or "admin"
    current_admin: deps.User = Depends(deps.get_current_active_admin)
):
    user = crud_user.get_user(db, user_id=user_id)
    if not user:
        raise NotFoundException(
            message=f"User with ID {user_id} not found",
            error_code="USER_NOT_FOUND"
        )
        
    user_update = UserUpdate(role=role)
    updated_user = crud_user.update_user(db, db_user=user, user_in=user_update)
    data = UserResponse.model_validate(updated_user).model_dump()
    return success_response(data=data, message=f"User role updated to {role}")
