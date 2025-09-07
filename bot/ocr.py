import logging
from typing import Optional

import httpx

from bot.config import settings

logger = logging.getLogger(__name__)


async def send_request_to_yandex_ocr(image_base64: str) -> dict:
    """
    Отправить изображение в OCR API Yandex.
    """
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {settings.IAM_TOKEN}',
        'x-folder-id': settings.FOLDER_ID,
        'x-data-logging-enabled': 'true',
    }
    data = {
        'mimeType': 'JPEG',
        'languageCodes': ['*'],
        'model': 'passport',
        'content': image_base64
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(settings.YANDEX_OCR_API_URL, headers=headers, json=data)
        response.raise_for_status()
        return response.json()


def parse_ocr_result(result: dict) -> Optional[dict]:
    """
    Извлечь поля паспорта из результата OCR.
    """
    try:
        entities = result['result']['textAnnotation'].get('entities', [])
        entity_map = {entity.get('name'): entity.get('text', '') for entity in entities}
        if not entity_map:
            return None
        return {
            'surname': (entity_map.get('surname') or 'нет').capitalize(),
            'name': (entity_map.get('name') or 'нет').capitalize(),
            'middle_name': (entity_map.get('middle_name') or 'нет').capitalize(),
            'birth_date': entity_map.get('birth_date', 'нет'),
            'issue_date': entity_map.get('issue_date', 'нет'),
        }
    except Exception:
        logger.exception('Error parsing OCR response')
        return None
