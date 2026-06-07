from __future__ import annotations

import smtplib
from email.message import EmailMessage

from app.utils.config import EmailConfig


def send_critical_alert(config: EmailConfig, subject: str, body: str) -> bool:
    if not config.enabled:
        return False
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = config.from_addr
    msg["To"] = config.to_addr
    msg.set_content(body)

    with smtplib.SMTP(config.smtp_host, config.smtp_port) as server:
        server.starttls()
        if config.username:
            server.login(config.username, config.password)
        server.send_message(msg)
    return True

