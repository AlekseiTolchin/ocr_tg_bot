import base64
import logging
from pathlib import Path
from typing import Union

import httpx

logger = logging.getLogger(__name__)


async def download_file(file_path: str, bot_token: str) -> Path:
    """
    Скачать файл из Telegram и сохранить его локально.
    """
    download_url = f'https://api.telegram.org/file/bot{bot_token}/{file_path}'
    photos_dir = ensure_photos_dir()
    photos_dir.mkdir(exist_ok=True)

    save_path = photos_dir / Path(file_path).name
    async with httpx.AsyncClient() as client:
        response = await client.get(download_url)
        response.raise_for_status()

        with open(save_path, 'wb') as file:
            file.write(response.content)
    return save_path


def ensure_photos_dir() -> Path:
    """
    Создать папку для фотографий, если её нет.
    """
    photos_dir = Path('photos/')
    photos_dir.mkdir(exist_ok=True)
    return photos_dir


def encode_file(file_path: Union[str, Path]) -> str:
    """
    Закодировать файл в строку base64.
    """
    with open(file_path, 'rb') as file:
        file_content = file.read()
    return base64.b64encode(file_content).decode('utf-8')


def clean_temp_file(path: Union[str, Path]) -> None:
    """
    Удалить временный файл.
    """
    try:
        path = Path(path)
        if path.exists():
            path.unlink()
            logger.info(f'Deleted temporary file: {path}')
    except Exception as e:
        logger.warning(f'Cannot delete file {path}: {e}')
