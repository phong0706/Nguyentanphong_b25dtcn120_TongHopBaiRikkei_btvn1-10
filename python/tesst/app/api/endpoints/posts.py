import os
import uuid
import shutil
from typing import Optional
from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session

from app.api import deps
from app.core.config import settings
from app.core.exceptions import NotFoundException, ForbiddenException
from app.core.response import success_response
from app.crud import post as crud_post
from app.crud import category as crud_category
from app.schemas.post import PostCreate, PostUpdate, PostResponse

router = APIRouter()

def save_uploaded_file(file: UploadFile) -> str:
    """
    Saves an uploaded file to the local storage path and returns the static URL path.
    """
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    # Generate unique filename to avoid collision
    file_ext = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4().hex}{file_ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, unique_filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Return path relative to the host
    return f"/static/uploads/{unique_filename}"

@router.post("", summary="Create a new post (with cover image upload)")
async def create_post(
    *,
    db: Session = Depends(deps.get_db),
    title: str = Form(...),
    content: str = Form(...),
    category_id: int = Form(...),
    file: Optional[UploadFile] = File(None),
    current_user: deps.User = Depends(deps.get_current_active_user)
):
    """
    Create a post with form fields and an optional cover image file upload.
    """
    # Check if category exists
    category = crud_category.get_category(db, category_id=category_id)
    if not category:
        raise NotFoundException(
            message=f"Category with ID {category_id} not found",
            error_code="CATEGORY_NOT_FOUND"
        )
        
    cover_image_path = None
    if file and file.filename:
        cover_image_path = save_uploaded_file(file)
        
    post_in = PostCreate(title=title, content=content, category_id=category_id)
    new_post = crud_post.create_post(db, post_in=post_in, user_id=current_user.id)
    
    if cover_image_path:
        # Save cover image path in database
        post_update_in = PostUpdate(cover_image=cover_image_path)
        new_post = crud_post.update_post(db, db_post=new_post, post_in=post_update_in)
        
    data = PostResponse.model_validate(new_post).model_dump()
    return success_response(
        data=data,
        message="Post created successfully",
        status_code=201
    )

@router.get("", summary="Get all posts")
def read_posts(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
):
    posts = crud_post.get_posts(db, skip=skip, limit=limit)
    data = [PostResponse.model_validate(p).model_dump() for p in posts]
    return success_response(data=data, message="Posts retrieved successfully")

@router.get("/{post_id}", summary="Get post by ID")
def read_post(
    post_id: int,
    db: Session = Depends(deps.get_db)
):
    post = crud_post.get_post(db, post_id=post_id)
    if not post:
        raise NotFoundException(
            message=f"Post with ID {post_id} not found",
            error_code="POST_NOT_FOUND"
        )
    data = PostResponse.model_validate(post).model_dump()
    return success_response(data=data, message="Post retrieved successfully")

@router.put("/{post_id}", summary="Update a post (Author or Admin only)")
async def update_post(
    *,
    db: Session = Depends(deps.get_db),
    post_id: int,
    title: Optional[str] = Form(None),
    content: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None),
    file: Optional[UploadFile] = File(None),
    current_user: deps.User = Depends(deps.get_current_active_user)
):
    post = crud_post.get_post(db, post_id=post_id)
    if not post:
        raise NotFoundException(
            message=f"Post with ID {post_id} not found",
            error_code="POST_NOT_FOUND"
        )
        
    # Check permissions (Only Author or Admin can update)
    if post.user_id != current_user.id and current_user.role != "admin":
        raise ForbiddenException(
            message="You do not have permission to modify this post",
            error_code="POST_MODIFICATION_FORBIDDEN"
        )
        
    # Handle optional fields
    post_update_data = {}
    if title is not None:
        post_update_data["title"] = title
    if content is not None:
        post_update_data["content"] = content
        
    if category_id is not None:
        category = crud_category.get_category(db, category_id=category_id)
        if not category:
            raise NotFoundException(
                message=f"Category with ID {category_id} not found",
                error_code="CATEGORY_NOT_FOUND"
            )
        post_update_data["category_id"] = category_id
        
    if file and file.filename:
        # Delete old file if exists
        if post.cover_image:
            old_file_relative_path = post.cover_image.lstrip("/")
            if os.path.exists(old_file_relative_path):
                try:
                    os.remove(old_file_relative_path)
                except Exception:
                    pass  # Ignore file deletion errors
                    
        cover_image_path = save_uploaded_file(file)
        post_update_data["cover_image"] = cover_image_path
        
    post_update_in = PostUpdate(**post_update_data)
    updated_post = crud_post.update_post(db, db_post=post, post_in=post_update_in)
    
    data = PostResponse.model_validate(updated_post).model_dump()
    return success_response(data=data, message="Post updated successfully")

@router.delete("/{post_id}", summary="Delete a post (Author or Admin only)")
def delete_post(
    *,
    db: Session = Depends(deps.get_db),
    post_id: int,
    current_user: deps.User = Depends(deps.get_current_active_user)
):
    post = crud_post.get_post(db, post_id=post_id)
    if not post:
        raise NotFoundException(
            message=f"Post with ID {post_id} not found",
            error_code="POST_NOT_FOUND"
        )
        
    # Check permissions
    if post.user_id != current_user.id and current_user.role != "admin":
        raise ForbiddenException(
            message="You do not have permission to delete this post",
            error_code="POST_DELETION_FORBIDDEN"
        )
        
    # Delete cover image file if exists
    if post.cover_image:
        old_file_relative_path = post.cover_image.lstrip("/")
        if os.path.exists(old_file_relative_path):
            try:
                os.remove(old_file_relative_path)
            except Exception:
                pass
                
    crud_post.delete_post(db, post_id=post_id)
    return success_response(message="Post deleted successfully")
