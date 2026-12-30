import json
import logging
import urllib.error
import urllib.request
from django.conf import settings

logger = logging.getLogger(__name__)


def send_contact_telegram_notification(contact) -> bool:
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return False

    subject = contact.subject or "Mavzu ko'rsatilmagan"
    text = (
        "📩 <b>Yangi portfolio xabari</b>\n"
        f"<b>Ism:</b> {contact.name}\n"
        f"<b>Email:</b> {contact.email}\n"
        f"<b>Mavzu:</b> {subject}\n\n"
        f"{contact.message}"
    )

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status == 200
    except (urllib.error.URLError, TimeoutError) as exc:
        logger.warning("Telegram notification failed for contact %s: %s", contact.pk, exc)
        return False
