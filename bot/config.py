from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    TG_BOT_TOKEN: str
    YANDEX_OCR_API_URL: str = 'https://ocr.api.cloud.yandex.net/ocr/v1/recognizeText'
    IAM_TOKEN: str
    FOLDER_ID: str

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

settings = Settings()
