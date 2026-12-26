from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Caminho da pasta backend/
BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "Stock Radar API"
    app_description: str = "API de monitoramento e análise de ações"
    app_version: str = "1.0.0"
    environment: str = "production"
    database_url: str = ""
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
    )


settings = Settings()