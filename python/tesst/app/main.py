import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, FileResponse

from app.core.config import settings
from app.core.database import Base, engine, SessionLocal
from app.core.exceptions import (
    APIException,
    api_exception_handler,
    validation_exception_handler,
    generic_exception_handler
)
from app.core.middleware import LoggingMiddleware
from app.api.api import api_router

# Initialize database tables on startup
Base.metadata.create_all(bind=engine)

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

# Create FastAPI instance
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Final Course Project Example combining Sessions 8 to 23 of FastAPI course.",
    version="1.0.0"
)

# CORS middleware configuration (Session 21, 22)
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Logging middleware (Session 21, 22)
app.add_middleware(LoggingMiddleware)

# Exception handlers (Session 8)
app.add_exception_handler(APIException, api_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Mount static files to serve uploads (Session 23)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include main router
app.include_router(api_router, prefix=settings.API_V1_STR)

# Database seeding for convenient testing
@app.on_event("startup")
def startup_db_seeding():
    db = SessionLocal()
    try:
        from app.models.user import User
        from app.core.security import get_password_hash
        
        # Check if admin user exists
        admin = db.query(User).filter(User.email == "admin@example.com").first()
        if not admin:
            admin_user = User(
                email="admin@example.com",
                hashed_password=get_password_hash("admin123"),
                full_name="System Administrator",
                role="admin",
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("Seeded default admin user: admin@example.com / admin123")
    except Exception as e:
        print(f"DB Seeding error: {e}")
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse, summary="Root Frontend SPA")
def serve_frontend():
    return FileResponse("static/index.html")

