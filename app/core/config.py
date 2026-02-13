from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Khittah Backend"
    env: str = "development"
    api_v1_prefix: str = "/api/v1"
    secret_key: str = "change_me"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./khittah.db"
    allowed_origins: str = "*"
    timezone: str = "Asia/Riyadh"
    currency: str = "SAR"


settings = Settings()
