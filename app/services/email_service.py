from fastapi_mail import ConnectionConfig, FastMail, MessageSchema
from pydantic import EmailStr

from app.config import (
    MAIL_USERNAME,
    MAIL_PASSWORD,
    MAIL_FROM,
    MAIL_PORT,
    MAIL_SERVER,
    MAIL_FROM_NAME,
)

conf = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,
    MAIL_PORT=MAIL_PORT,
    MAIL_SERVER=MAIL_SERVER,
    MAIL_FROM_NAME=MAIL_FROM_NAME,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
)


async def send_verification_email(email: EmailStr, token: str):
    verification_link = (
        f"http://127.0.0.1:8000/auth/verify-email?token={token}"
    )

    message = MessageSchema(
        subject="Verify Your Email - Resume AI",
        recipients=[email],
        body=f"""
Hello,

Welcome to Resume AI.

Please click the link below to verify your email:

{verification_link}

If you did not create this account, you can safely ignore this email.

Thank you,
Resume AI Team
        """,
        subtype="plain",
    )

    fm = FastMail(conf)
    await fm.send_message(message)