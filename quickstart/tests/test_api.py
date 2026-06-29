"""
Integration tests for the generated FastAPI application.
Run from quickstart/ directory: pytest tests/ -v
"""
import base64
import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from unittest.mock import patch

TEST_DB_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    from app.database import Base, get_db
    from app.main import app

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with patch("init_data.SessionLocal", TestingSession), \
         patch("init_data.create_tables", lambda: None):
        from init_data import load
        load()

    yield

    Base.metadata.drop_all(bind=engine)
    if os.path.exists("test.db"):
        os.remove("test.db")


@pytest.fixture(scope="session")
def client(setup_db):
    from app.main import app
    with TestClient(app, raise_server_exceptions=True) as c:
        yield c


def auth_header(login: str, password: str) -> dict:
    token = base64.b64encode(f"{login}:{password}".encode()).decode()
    return {"Authorization": f"Basic {token}"}


# ── Root & Docs ──────────────────────────────────────────────────────────────

class TestDocs:
    def test_root_redirects_to_ui(self, client):
        r = client.get("/", follow_redirects=False)
        assert r.status_code in (301, 302, 307, 308)
        assert r.headers["location"] in ("/authors/", "/docs")

    def test_swagger_ui_available(self, client):
        r = client.get("/docs")
        assert r.status_code == 200
        assert "swagger" in r.text.lower()

    def test_redoc_available(self, client):
        r = client.get("/redoc")
        assert r.status_code == 200

    def test_openapi_has_all_entities(self, client):
        r = client.get("/openapi.json")
        assert r.status_code == 200
        paths = r.json()["paths"]
        for entity in ["authors", "books", "users", "roles", "projects", "passports"]:
            assert any(entity in p for p in paths), f"Missing routes for {entity}"


# ── Authentication ───────────────────────────────────────────────────────────

class TestAuth:
    def test_admin_login_succeeds(self, client):
        r = client.get("/api/me", headers=auth_header("admin", "admin"))
        assert r.status_code == 200
        body = r.json()
        assert body["login"] == "admin"
        assert body["isEnabled"] is True

    def test_user_login_succeeds(self, client):
        r = client.get("/api/me", headers=auth_header("user", "user"))
        assert r.status_code == 200
        assert r.json()["login"] == "user"

    def test_wrong_password_returns_401(self, client):
        r = client.get("/api/me", headers=auth_header("admin", "wrongpassword"))
        assert r.status_code == 401

    def test_unknown_user_returns_401(self, client):
        r = client.get("/api/me", headers=auth_header("nobody", "x"))
        assert r.status_code == 401

    def test_no_credentials_returns_401(self, client):
        r = client.get("/api/me")
        assert r.status_code == 401


# ── Authors ──────────────────────────────────────────────────────────────────

class TestAuthors:
    def test_page_first_page(self, client):
        r = client.post("/authors/page", json={"page": 0, "size": 10})
        assert r.status_code == 200
        body = r.json()
        assert body["total_elements"] >= 28
        assert body["total_pages"] >= 3
        assert len(body["content"]) == 10

    def test_page_second_page(self, client):
        r = client.post("/authors/page", json={"page": 1, "size": 10})
        assert r.status_code == 200
        assert len(r.json()["content"]) == 10

    def test_get_author_by_id(self, client):
        r = client.get("/authors/-1")
        assert r.status_code == 200
        body = r.json()
        assert body["firstName"] == "John01"
        assert body["lastName"] == "Doe01"

    def test_get_nonexistent_author_returns_404(self, client):
        r = client.get("/authors/99999")
        assert r.status_code == 404

    def test_complete_finds_jagger(self, client):
        r = client.post("/authors/complete", json={"query": "jagger"})
        assert r.status_code == 200
        assert any(a["lastName"] == "Jagger" for a in r.json())

    def test_complete_finds_multiple_bobs(self, client):
        r = client.post("/authors/complete", json={"query": "bob"})
        assert r.status_code == 200
        results = r.json()
        first_names = [a["firstName"] for a in results]
        assert first_names.count("Bob") >= 2

    def test_create_update_delete_lifecycle(self, client):
        r = client.post("/authors", json={"firstName": "Victor", "lastName": "Hugo"})
        assert r.status_code == 201
        aid = r.json()["id"]

        r = client.get(f"/authors/{aid}")
        assert r.json()["lastName"] == "Hugo"

        r = client.put(f"/authors/{aid}", json={"firstName": "Victor-Marie"})
        assert r.status_code == 200
        assert r.json()["firstName"] == "Victor-Marie"

        r = client.delete(f"/authors/{aid}")
        assert r.status_code == 204

        assert client.get(f"/authors/{aid}").status_code == 404


# ── Books ─────────────────────────────────────────────────────────────────────

class TestBooks:
    def test_page_has_14_books(self, client):
        r = client.post("/books/page", json={"page": 0, "size": 20})
        assert r.status_code == 200
        assert r.json()["total_elements"] >= 14

    def test_first_book_title(self, client):
        r = client.get("/books/-1")
        assert r.status_code == 200
        assert r.json()["title"] == "Learn Angular"

    def test_complete_book_search(self, client):
        r = client.post("/books/complete", json={"query": "angular"})
        assert r.status_code == 200
        assert len(r.json()) >= 2


# ── Users ─────────────────────────────────────────────────────────────────────

class TestUsers:
    def test_page_has_2_users(self, client):
        r = client.post("/users/page", json={"page": 0, "size": 10})
        assert r.status_code == 200
        assert r.json()["total_elements"] >= 2

    def test_get_admin_user(self, client):
        r = client.get("/users/-1")
        assert r.status_code == 200
        assert r.json()["login"] == "admin"


# ── Projects ──────────────────────────────────────────────────────────────────

class TestProjects:
    def test_primeng_project_exists(self, client):
        r = client.post("/projects/page", json={"page": 0, "size": 10})
        assert r.status_code == 200
        names = [p["name"] for p in r.json()["content"]]
        assert "PrimeNG" in names
