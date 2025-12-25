from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "AI Template"
    log_level: str = "INFO"
    artifact_dir: str = "artifacts"
    seed: int = 42


settings = Settings()
