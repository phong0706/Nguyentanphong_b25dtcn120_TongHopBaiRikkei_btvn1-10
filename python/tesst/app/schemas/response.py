from typing import Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar("T")

class StandardResponse(BaseModel, Generic[T]):
    success: bool
    message: str
    data: Optional[T] = None

class StandardErrorResponse(BaseModel):
    success: bool = False
    message: str
    error_code: str
    details: Optional[str | list | dict] = None
