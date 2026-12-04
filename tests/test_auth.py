"""Tests for registration, login, logout, and the current-user endpoint."""


def register(client, email="new@example.com", password="GoodPass123"):
    return client.post("/register", json={"email": email, "password": password})


def test_register_creates_account_and_logs_in(client):
    response = register(client)
    assert response.status_code == 201

    # Registering should also start a session
    me = client.get("/api/me")
    assert me.status_code == 200
    assert me.get_json()["email"] == "new@example.com"


def test_register_rejects_non_json_body(client):
    response = client.post("/register", data="not json", content_type="text/plain")
    assert response.status_code == 400


def test_register_requires_email_and_password(client):
    response = client.post("/register", json={"email": "", "password": ""})
    assert response.status_code == 400
    assert "required" in response.get_json()["error"]


def test_register_rejects_short_password(client):
    response = register(client, password="Ab1")
    assert response.status_code == 400
    assert "8 characters" in response.get_json()["error"]


def test_register_requires_uppercase(client):
    response = register(client, password="lowercase123")
    assert response.status_code == 400
    assert "uppercase" in response.get_json()["error"]


def test_register_requires_lowercase(client):
    response = register(client, password="UPPERCASE123")
    assert response.status_code == 400
    assert "lowercase" in response.get_json()["error"]


def test_register_requires_number(client):
    response = register(client, password="NoNumbersHere")
    assert response.status_code == 400
    assert "number" in response.get_json()["error"]


def test_register_rejects_duplicate_email_any_case(client, user):
    # The fixture user is test@example.com; capitalization must not bypass the check
    response = register(client, email="TEST@Example.com")
    assert response.status_code == 400
    assert "already exists" in response.get_json()["error"]


def test_login_succeeds_with_correct_password(client, user):
    response = client.post("/login", json={"email": "test@example.com", "password": "TestPass123"})
    assert response.status_code == 200
    assert client.get("/api/me").status_code == 200


def test_login_rejects_wrong_password(client, user):
    response = client.post("/login", json={"email": "test@example.com", "password": "WrongPass123"})
    assert response.status_code == 401


def test_login_rejects_unknown_email(client):
    response = client.post("/login", json={"email": "nobody@example.com", "password": "TestPass123"})
    assert response.status_code == 401


def test_login_rejects_non_json_body(client):
    response = client.post("/login", data="not json", content_type="text/plain")
    assert response.status_code == 400


def test_logout_ends_session(auth_client):
    assert auth_client.get("/api/me").status_code == 200
    response = auth_client.post("/logout")
    assert response.status_code == 200
    assert auth_client.get("/api/me").status_code == 401


def test_me_requires_login(client):
    assert client.get("/api/me").status_code == 401
