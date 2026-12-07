"""
Email the site owner when someone uses the contact form.

Uses Resend's HTTPS API (stdlib only, no new dependency). Plain SMTP is not
used because free Render web services block outbound SMTP ports; HTTPS works.

Delivery is best-effort and never raises: the message is already stored in the
database (and visible in the dashboard inbox) before this runs, so an email
problem must not turn a visitor's successful submit into an error.
"""
import json
import logging
import threading
import urllib.request

from django.conf import settings

logger = logging.getLogger(__name__)

RESEND_URL = 'https://api.resend.com/emails'


def _send(payload: dict) -> bool:
    api_key = settings.RESEND_API_KEY
    if not api_key or not settings.CONTACT_TO_EMAIL:
        logger.warning('Contact email not sent: RESEND_API_KEY / CONTACT_TO_EMAIL not configured.')
        return False
    request = urllib.request.Request(
        RESEND_URL,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'User-Agent': 'portfolio-api/1.0',
        },
        method='POST',
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return 200 <= response.status < 300
    except Exception:  # noqa: BLE001 - delivery must never break the request
        logger.exception('Contact email delivery failed.')
        return False


def build_payload(message) -> dict:
    return {
        'from': settings.CONTACT_FROM_EMAIL,
        'to': [settings.CONTACT_TO_EMAIL],
        'reply_to': message.email,  # hitting Reply answers the visitor directly
        'subject': f'Portfolio message from {message.name}'[:120],
        'text': f'From: {message.name} <{message.email}>\n\n{message.message}\n',
    }


def notify_new_message(message) -> None:
    """Send in a background thread so the visitor is not kept waiting."""
    payload = build_payload(message)
    threading.Thread(target=_send, args=(payload,), daemon=True).start()
