from typing import Optional
from pydantic import BaseModel
from app.schemas.user import UserResponse
from app.schemas.category import CategoryResponse

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    category_id: int

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[int] = None
    cover_image: Optional[str] = None

class PostResponse(PostBase):
    id: int
    cover_image: Optional[str] = None
    user_id: int
    category_id: int
    author: UserResponse
    category: CategoryResponse

    class Config:
        from_attributes = True
