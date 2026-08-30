from datetime import datetime, timedelta

import jwt

from src.utils.settings import settings

from unittest.mock import patch


# --------------------------------------------------
# Registration
# --------------------------------------------------

@patch("src.user.controller.send_email")
def test_register_user(mock_send_email, client):

    response = client.post(
        "/user/register",
        json={
            "name": "Aryan",
            "username": "aryan_test",
            "hash_password": "testpassword",
            "email": "aryan_test@example.com"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Aryan"
    assert data["username"] == "aryan_test"
    assert data["email"] == "aryan_test@example.com"

    assert "hash_password" not in data

    mock_send_email.assert_called_once()


def test_register_duplicate_username(client, test_user):

    response = client.post(
        "/user/register",
        json={
            "name": "Another User",
            "username": "testuser",
            "hash_password": "testpassword",
            "email": "another@example.com"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "User already exists!"


def test_register_duplicate_email(client, test_user):

    response = client.post(
        "/user/register",
        json={
            "name": "Another User",
            "username": "anotheruser",
            "hash_password": "testpassword",
            "email": "test@example.com"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists!"


# --------------------------------------------------
# Login
# --------------------------------------------------

def test_login_success(client, test_user):

    response = client.post(
        "/user/login",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, test_user):

    response = client.post(
        "/user/login",
        data={
            "username": "testuser",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect password!"


def test_login_nonexistent_user(client):

    response = client.post(
        "/user/login",
        data={
            "username": "doesnotexist",
            "password": "testpassword"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "User does not exist!"


# --------------------------------------------------
# JWT Authentication
# --------------------------------------------------

def test_is_authenticated(client, test_user):

    login_response = client.post(
        "/user/login",
        data={
            "username": "testuser",
            "password": "testpassword"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.get(
        "/user/is-auth",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == test_user.id
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"


def test_is_authenticated_without_token(client):

    response = client.get("/user/is-auth")

    assert response.status_code == 401


def test_is_authenticated_invalid_token(client):

    response = client.get(
        "/user/is-auth",
        headers={
            "Authorization": "Bearer invalid.token.here"
        }
    )

    assert response.status_code == 401


def test_is_authenticated_expired_token(client):

    expired_token = jwt.encode(
        {
            "_id": 1,
            "exp": (
                datetime.now() - timedelta(minutes=10)
            ).timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    response = client.get(
        "/user/is-auth",
        headers={
            "Authorization": f"Bearer {expired_token}"
        }
    )

    assert response.status_code == 401


def test_is_authenticated_nonexistent_user(client):

    token = jwt.encode(
        {
            "_id": 999999,
            "exp": (
                datetime.now() + timedelta(minutes=10)
            ).timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    response = client.get(
        "/user/is-auth",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401