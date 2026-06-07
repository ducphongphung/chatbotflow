from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os

class Settings(BaseSettings):
    # API key sẽ được đọc từ .env hoặc môi trường hệ thống
    GEMINI_API_KEY: Optional[str] = None
    APP_ENV: str = "local"
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Ưu tiên load từ file .env ở thư mục root nếu có chạy local
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
