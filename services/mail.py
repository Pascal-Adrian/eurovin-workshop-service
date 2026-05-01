import smtplib
from email.mime.text import MIMEText

from settings import get_settings

_settings = get_settings()


def send_verification_email(to_email: str, token: str) -> None:
    verify_url = f"{_settings.app_base_url}/auth/verify-email?token={token}"

    msg = MIMEText(f"Click the link below to verify your email:\n\n{verify_url}")
    msg["Subject"] = "Verify your email"
    msg["From"] = _settings.smtp_user
    msg["To"] = to_email

    with smtplib.SMTP(_settings.smtp_host, _settings.smtp_port, timeout=10) as server:
        server.starttls()
        server.login(_settings.smtp_user, _settings.smtp_password)
        server.sendmail(_settings.smtp_user, to_email, msg.as_string())
