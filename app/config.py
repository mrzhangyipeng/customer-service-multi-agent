from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    app_name: str = "Customer Service Multi-Agent Demo"
    app_version: str = "0.1.0"
    environment: str = "local"
    api_prefix: str = ""
    log_level: str = "INFO"
    auto_create_ticket_on_complaint: bool = True
    auto_create_ticket_on_handoff: bool = True

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
