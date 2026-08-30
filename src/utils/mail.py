from fastapi_mail import (
    FastMail,
    MessageSchema,
    ConnectionConfig,
    MessageType
)

from pydantic import BaseModel
from typing import List

from src.utils.settings import settings


class EmailSchema(BaseModel):
    email: List[str]


conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_FROM_NAME="TaskFlow",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)


# ============================================================
# Registration Email
# ============================================================

async def send_email(emails: List[str]):

    html = """
    <p>Hi,</p>

    <p>
        Thanks for registering with TaskFlow.
        Our team will connect with you soon.
    </p>
    """

    message = MessageSchema(
        subject="Registration Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html
    )

    fm = FastMail(conf)

    await fm.send_message(message)

    print("Registration email has been sent")


# ============================================================
# Password Reset Email
# ============================================================

async def send_password_reset_email(
    email: str,
    reset_link: str
):

    html = f"""
    <h2>TaskFlow Password Reset</h2>

    <p>Hello,</p>

    <p>
        We received a request to reset your TaskFlow password.
    </p>

    <p>
        Click the button below to create a new password:
    </p>

    <p>
        <a href="{reset_link}"
           style="
               display:inline-block;
               padding:12px 20px;
               background:#2563eb;
               color:white;
               text-decoration:none;
               border-radius:6px;
               font-weight:bold;
           ">
            Reset Password
        </a>
    </p>

    <p>
        This link will expire in <strong>15 minutes</strong>.
    </p>

    <p>
        If you did not request a password reset,
        you can safely ignore this email.
    </p>

    <p>
        Regards,<br>
        TaskFlow Team
    </p>
    """

    message = MessageSchema(
        subject="TaskFlow - Password Reset",
        recipients=[email],
        body=html,
        subtype=MessageType.html
    )

    fm = FastMail(conf)

    await fm.send_message(message)

    print("Password reset email has been sent")