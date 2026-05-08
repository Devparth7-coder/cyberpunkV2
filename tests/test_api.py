from uuid import uuid4

from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_healthcheck() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_dashboard_overview() -> None:
    response = client.get("/api/dashboard/overview")
    assert response.status_code == 200
    payload = response.json()
    assert payload["player_name"] == "CipherRift"
    assert len(payload["missions"]) >= 1


def test_signup_and_login_flow() -> None:
    username = f"pilot_{uuid4().hex[:8]}"
    email = f"{username}@neuralnexus.ai"

    signup = client.post(
        "/api/auth/signup",
        json={
            "email": email,
            "username": username,
            "password": "LaunchPad#2026",
        },
    )
    assert signup.status_code == 201
    assert signup.json()["profile"]["handle"] == username

    login = client.post(
        "/api/auth/login",
        json={
            "identity": username,
            "password": "LaunchPad#2026",
        },
    )
    assert login.status_code == 200
    assert login.json()["token_type"] == "bearer"
