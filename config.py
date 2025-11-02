from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore'  # Ignore extra fields from .env file
    )

    OPEN_ROUTER_API_KEY: Optional[str] = None
    OPENROUTER_URL_BASE: Optional[str] = None
    OPENROUTER_MODEL_NAME: Optional[str] = None

    GROQ_API_KEY: Optional[str] = None
    LLM_MODEL_NAME: Optional[str] = None


settings = Settings()