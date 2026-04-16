from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Application
    app_name: str = "ottimate-channels"
    debug: bool = False

    # Database
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ottimate_channels"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Ottimate API
    ottimate_api_base_url: str = "https://api.ottimate.com"
    ottimate_api_key: str = ""

    # Slack
    slack_bot_token: str = ""
    slack_signing_secret: str = ""


settings = Settings()
