from functools import lru_cache

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

MIN_SECRET_LENGTH = 32
DEV_SECRETS = frozenset(
    {
        "dev_access_secret_change_me_32bytes",
        "dev_media_secret_change_me_32b",
    }
)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "VideoPortal"
    app_env: str = "dev"
    enable_api_docs: bool = True

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "videoportal"
    postgres_user: str = "videoportal"
    postgres_password: str = "videoportal_password"

    redis_url: str = "redis://localhost:6379/0"

    jwt_access_secret: str = "dev_access_secret_change_me_32bytes"
    jwt_access_ttl_seconds: int = 15 * 60
    refresh_ttl_seconds: int = 7 * 24 * 60 * 60
    cookie_secure: bool = False

    media_secret: str = "dev_media_secret_change_me_32b"
    media_url_ttl_seconds: int = 6 * 60 * 60

    s3_endpoint_url: str = "http://localhost:9000"
    s3_public_endpoint_url: str = "http://localhost:8080"
    s3_access_key: str = "videoportal"
    s3_secret_key: str = "videoportal_storage_secret"
    s3_region: str = "us-east-1"
    s3_bucket_originals: str = "videoportal-originals"
    s3_bucket_hls: str = "videoportal-hls"
    s3_bucket_images: str = "videoportal-images"

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8080"

    bootstrap_admin_username: str = ""
    bootstrap_admin_email: str = ""
    bootstrap_admin_password: str = ""

    max_upload_bytes: int = Field(default=2 * 1024 * 1024 * 1024)

    @model_validator(mode="after")
    def _check_production(self) -> "Settings":
        if not self.is_production:
            return self
        problems = [
            f"{name} must be a unique secret of at least {MIN_SECRET_LENGTH} characters"
            for name, value in (
                ("JWT_ACCESS_SECRET", self.jwt_access_secret),
                ("MEDIA_SECRET", self.media_secret),
            )
            if value in DEV_SECRETS or len(value) < MIN_SECRET_LENGTH
        ]
        if not self.cookie_secure:
            problems.append("COOKIE_SECURE must be true")
        if problems:
            raise ValueError("Unsafe production settings: " + "; ".join(problems))
        return self

    @property
    def async_database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def sync_database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def cors_origin_list(self) -> list[str]:
        return [item.strip() for item in self.cors_origins.split(",") if item.strip()]

    @property
    def is_production(self) -> bool:
        return self.app_env == "prod"


@lru_cache
def get_settings() -> Settings:
    return Settings()
