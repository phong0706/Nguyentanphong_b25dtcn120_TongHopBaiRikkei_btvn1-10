from datetime import timedelta
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core import security
from app.core.config import settings
from app.core.exceptions import BadRequestException, UnauthorizedException
from app.core.response import success_response
from app.api import deps
from app.crud import user as crud_user
from app.schemas.user import UserCreate, UserResponse

router = APIRouter()

@router.post("/register", summary="Register a new user")
def register(
    *,
    db: Session = Depends(deps.get_db),
    user_in: UserCreate
):
    """
    Register a new user account.
    """
    db_user = crud_user.get_user_by_email(db, email=user_in.email)
    if db_user:
        raise BadRequestException(
            message="A user with this email already exists in the system.",
            error_code="EMAIL_ALREADY_EXISTS"
        )
    
    new_user = crud_user.create_user(db, user_in=user_in)
    user_data = UserResponse.model_validate(new_user).model_dump()
    return success_response(
        data=user_data,
        message="User successfully registered",
        status_code=210  # Standard session code, or just 201 Created
    )

@router.post("/login", summary="Access Token login")
def login(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
):
    """
    OAuth2 compatible token login, retrieve access token.
    """
    user = crud_user.get_user_by_email(db, email=form_data.username)
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise UnauthorizedException(
            message="Incorrect email or password",
            error_code="INCORRECT_CREDENTIALS"
        )
    elif not user.is_active:
        raise UnauthorizedException(
            message="Inactive user account",
            error_code="INACTIVE_USER"
        )
        
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = security.create_access_token(
        subject=user.email, expires_delta=access_token_expires
    )
    
    return success_response(
        data={
            "access_token": access_token,
            "token_type": "bearer"
        },
        message="Login successful"
    )

@router.get("/me", summary="Get current user details")
def read_user_me(
    current_user: deps.User = Depends(deps.get_current_active_user)
):
    """
    Get current logged in user details.
    """
    user_data = UserResponse.model_validate(current_user).model_dump()
    return success_response(
        data=user_data,
        message="Profile retrieved successfully"
    )
