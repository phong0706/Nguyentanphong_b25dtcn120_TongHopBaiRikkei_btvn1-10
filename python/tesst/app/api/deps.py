from typing import Generator
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import SessionLocal
from app.core.security import decode_access_token
from app.core.exceptions import UnauthorizedException, ForbiddenException, NotFoundException
from app.models.user import User
from app.crud import user as crud_user

# OAuth2 scheme definition
# tokenUrl points to login endpoint
reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login"
)

def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency. Yields a session and closes it on cleanup.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
    db: Session = Depends(get_db), 
    token: str = Depends(reusable_oauth2)
) -> User:
    """
    Extracts user email from JWT, looks up and returns the User model from DB.
    """
    email = decode_access_token(token)
    if not email:
        raise UnauthorizedException(
            message="Could not validate credentials", 
            error_code="COULD_NOT_VALIDATE_CREDENTIALS"
        )
    
    db_user = crud_user.get_user_by_email(db, email=email)
    if not db_user:
        raise NotFoundException(
            message="User not found", 
            error_code="USER_NOT_FOUND"
        )
        
    return db_user

def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Verifies that the current user is active.
    """
    if not current_user.is_active:
        raise ForbiddenException(
            message="Inactive user", 
            error_code="INACTIVE_USER"
        )
    return current_user

def get_current_active_admin(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    Verifies that the active user is an admin.
    """
    if current_user.role != "admin":
        raise ForbiddenException(
            message="The user does not have enough privileges", 
            error_code="INSUFFICIENT_PRIVILEGES"
        )
    return current_user
