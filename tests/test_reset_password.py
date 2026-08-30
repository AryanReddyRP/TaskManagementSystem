import jwt
from datetime import datetime, timedelta

from src.utils.settings import settings


# ============================================================
# Forgot Password
# ============================================================

def test_forgot_password_existing_email(client, test_user, monkeypatch):
    """
    Existing email should return 200 and trigger the
    password-reset email function.
    """

    email_sent = {"called": False}

    def mock_send_password_reset_email(email, reset_link):
        email_sent["called"] = True

    monkeypatch.setattr(
        "src.user.controller.send_password_reset_email",
        mock_send_password_reset_email
    )

    response = client.post(
        "/user/forgot-password",
        json={
            "email": test_user.email
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == (
        "If the email exists, a password reset link has been sent."
    )

    assert email_sent["called"] is True


# ============================================================
# Forgot Password - Non Existing Email
# ============================================================

def test_forgot_password_nonexistent_email(client):

    response = client.post(
        "/user/forgot-password",
        json={
            "email": "doesnotexist@example.com"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == (
        "If the email exists, a password reset link has been sent."
    )


# ============================================================
# Reset Password - Valid Token
# ============================================================

def test_reset_password_valid_token(client, test_user):

    exp_time = datetime.now() + timedelta(minutes=15)

    reset_token = jwt.encode(
        {
            "_id": test_user.id,
            "purpose": "password_reset",
            "exp": exp_time.timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    response = client.post(
        "/user/reset-password",
        json={
            "token": reset_token,
            "new_password": "newpassword123"
        }
    )

    assert response.status_code == 200


# ============================================================
# Login With New Password
# ============================================================

def test_login_with_new_password(client, test_user):

    exp_time = datetime.now() + timedelta(minutes=15)

    reset_token = jwt.encode(
        {
            "_id": test_user.id,
            "purpose": "password_reset",
            "exp": exp_time.timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    # Reset password
    reset_response = client.post(
        "/user/reset-password",
        json={
            "token": reset_token,
            "new_password": "newpassword123"
        }
    )

    assert reset_response.status_code == 200

    # Login using new password
    login_response = client.post(
        "/user/login",
        data={
            "username": test_user.username,
            "password": "newpassword123"
        }
    )

    assert login_response.status_code == 200

    data = login_response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


# ============================================================
# Reset Password - Invalid Token
# ============================================================

def test_reset_password_invalid_token(client):

    response = client.post(
        "/user/reset-password",
        json={
            "token": "this-is-an-invalid-token",
            "new_password": "newpassword123"
        }
    )

    assert response.status_code in [400, 401]


# ============================================================
# Reset Password - Expired Token
# ============================================================

def test_reset_password_expired_token(client, test_user):

    exp_time = datetime.now() - timedelta(minutes=1)

    expired_token = jwt.encode(
        {
            "_id": test_user.id,
            "purpose": "password_reset",
            "exp": exp_time.timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    response = client.post(
        "/user/reset-password",
        json={
            "token": expired_token,
            "new_password": "newpassword123"
        }
    )

    assert response.status_code in [400, 401]