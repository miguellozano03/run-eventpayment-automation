import logging

import httpx

from app.config import settings
from app.schemas import RegistrationWebhookPayload

logger = logging.getLogger(__name__)


def send_registration_webhook(payload: RegistrationWebhookPayload) -> None:
    if not settings.N8N_REGISTRATION_WEBHOOK_URL:
        return

    headers: dict[str, str] = {}
    if settings.N8N_WEBHOOK_SECRET:
        headers["X-Webhook-Secret"] = settings.N8N_WEBHOOK_SECRET

    try:
        with httpx.Client(timeout=2.0) as client:
            response = client.post(
                settings.N8N_REGISTRATION_WEBHOOK_URL,
                json=payload.model_dump(mode="json"),
                headers=headers,
            )
            response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning(
            "n8n webhook failed for registration_id=%s: %s",
            payload.registration_id,
            exc,
        )
