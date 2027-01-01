from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central application configuration.

    Values are loaded from environment variables or .env.
    Environment variables take precedence over .env values.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        env_ignore_empty=True,
    )

    # Application
    APP_NAME: str = "BuildTrace"
    APP_ENV: Literal["development", "testing", "staging", "production"] = (
        "development"
    )
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"

    # API
    API_V1_PREFIX: str = "/api/v1"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = Field(default=8000, ge=1, le=65535)

    # CORS
    CORS_ORIGINS: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173"]
    )

    # Database
    DATABASE_URL: SecretStr = SecretStr(
        "postgresql+psycopg://postgres:postgres@localhost:5432/buildtrace"
    )
    DB_POOL_SIZE: int = Field(default=10, ge=1)
    DB_MAX_OVERFLOW: int = Field(default=20, ge=0)
    DB_POOL_TIMEOUT: int = Field(default=30, ge=1)
    DB_POOL_RECYCLE: int = Field(default=1800, ge=1)
    DB_ECHO: bool = False

    # Redis
    REDIS_URL: SecretStr = SecretStr("redis://localhost:6379/0")

    # Celery
    CELERY_TASK_RETRY_LIMIT: int = Field(default=3, ge=0)
    CELERY_TASK_RETRY_DELAY: int = Field(default=60, ge=1)

    # GitHub App
    GITHUB_APP_ID: str | None = None
    GITHUB_PRIVATE_KEY: SecretStr | None = None
    GITHUB_PRIVATE_KEY_PATH: str | None = None
    GITHUB_WEBHOOK_SECRET: SecretStr | None = None

    GITHUB_API_URL: str = "https://api.github.com"
    GITHUB_API_VERSION: str = "2022-11-28"

    # AI configuration
    AI_PROVIDER: Literal["ollama", "groq", "openai"] = "ollama"
    AI_MODEL: str = "llama3.1"
    AI_BASE_URL: str = "http://localhost:11434"
    AI_API_KEY: SecretStr | None = None
    AI_TIMEOUT: int = Field(default=120, ge=1)
    AI_TEMPERATURE: float = Field(default=0.1, ge=0.0, le=2.0)
    AI_MAX_TOKENS: int = Field(default=2048, ge=1)

    # Log processing
    MAX_LOG_SIZE_MB: int = Field(default=20, ge=1)
    LOG_RETENTION_DAYS: int = Field(default=7, ge=1)

    @property
    def database_url(self) -> str:
        """Return the database connection URL."""
        return self.DATABASE_URL.get_secret_value()

    @property
    def redis_url(self) -> str:
        """Return the Redis connection URL."""
        return self.REDIS_URL.get_secret_value()


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Return a cached application settings instance.

    Caching prevents repeatedly reading and validating environment
    variables throughout the application.
    """
    return Settings()


settings = get_settings()