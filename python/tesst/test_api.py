import io
from fastapi.testclient import TestClient
from app.main import app
from app.core.database import Base, engine, SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

# Ensure clean database tables for testing
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

# Manually seed admin user for testing
db = SessionLocal()
try:
    admin_user = User(
        email="admin@example.com",
        hashed_password=get_password_hash("admin123"),
        full_name="System Administrator",
        role="admin",
        is_active=True
    )
    db.add(admin_user)
    db.commit()
finally:
    db.close()

client = TestClient(app)

def test_flow():
    print("--- STARTING API VERIFICATION ---")

    # 1. Health check (HTML SPA)
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    print("[OK] HTML Root Route Checked")

    # 2. Register new user
    user_payload = {
        "email": "user@example.com",
        "password": "userpassword",
        "full_name": "Nguyen Van A"
    }
    response = client.post("/api/v1/auth/register", json=user_payload)
    assert response.status_code == 210
    json_data = response.json()
    assert json_data["success"] is True
    assert json_data["data"]["email"] == "user@example.com"
    print("[OK] User Registration Passed")

    # 3. Login as User
    login_payload = {
        "username": "user@example.com",
        "password": "userpassword"
    }
    response = client.post("/api/v1/auth/login", data=login_payload)
    assert response.status_code == 200
    user_token = response.json()["data"]["access_token"]
    user_headers = {"Authorization": f"Bearer {user_token}"}
    print("[OK] User Login Passed")

    # 4. Access "me" profile
    response = client.get("/api/v1/auth/me", headers=user_headers)
    assert response.status_code == 200
    assert response.json()["data"]["email"] == "user@example.com"
    print("[OK] Profile Fetch Passed")

    # 5. Create category as Admin
    admin_login_payload = {
        "username": "admin@example.com",
        "password": "admin123"
    }
    response = client.post("/api/v1/auth/login", data=admin_login_payload)
    assert response.status_code == 200
    admin_token = response.json()["data"]["access_token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    category_payload = {
        "name": "Programming",
        "slug": "programming"
    }
    response = client.post("/api/v1/categories", json=category_payload, headers=admin_headers)
    assert response.status_code == 201
    category_id = response.json()["data"]["id"]
    print(f"[OK] Category Creation by Admin Passed (ID: {category_id})")

    # 6. Try to create category as regular user (should fail with Forbidden 403)
    response = client.post("/api/v1/categories", json=category_payload, headers=user_headers)
    assert response.status_code == 403
    assert response.json()["success"] is False
    assert response.json()["error_code"] == "INSUFFICIENT_PRIVILEGES"
    print("[OK] Authorization Check Passed (User cannot create Category)")

    # 7. Create a post with cover image (Multipart/Form data) as User
    post_form = {
        "title": "Learning FastAPI",
        "content": "This is a tutorial post about how to learn FastAPI effectively.",
        "category_id": str(category_id)
    }
    # Mock cover image file
    file_content = b"fake image bytes"
    file_mock = ("test_image.png", io.BytesIO(file_content), "image/png")
    
    response = client.post(
        "/api/v1/posts",
        data=post_form,
        files={"file": file_mock},
        headers=user_headers
    )
    assert response.status_code == 201
    post_id = response.json()["data"]["id"]
    cover_image_url = response.json()["data"]["cover_image"]
    assert cover_image_url is not None
    assert cover_image_url.startswith("/static/uploads/")
    print(f"[OK] Post Creation with File Upload Passed (ID: {post_id}, Cover: {cover_image_url})")

    # 8. Check that file is accessible statically
    response = client.get(cover_image_url)
    assert response.status_code == 200
    assert response.content == file_content
    print("[OK] Static File Serving Check Passed")

    # 9. Get all posts
    response = client.get("/api/v1/posts")
    assert response.status_code == 200
    assert len(response.json()["data"]) == 1
    assert response.json()["data"][0]["author"]["email"] == "user@example.com"
    assert response.json()["data"][0]["category"]["slug"] == "programming"
    print("[OK] Post Query with Relationships Passed")

    # 10. Delete category as Admin
    response = client.delete(f"/api/v1/categories/{category_id}", headers=admin_headers)
    assert response.status_code == 200
    print("[OK] Category Deletion by Admin Passed")

    # 11. Post query should be empty due to CASCADE delete
    response = client.get("/api/v1/posts")
    assert response.status_code == 200
    assert len(response.json()["data"]) == 0
    print("[OK] Cascade DB Relationship Delete Passed")

    print("\n--- ALL TESTS PASSED SUCCESSFULLY! ---")

if __name__ == "__main__":
    test_flow()
