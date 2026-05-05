from functools import lru_cache
from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_ALLOWED_JWT_ALGORITHMS = {"HS256", "HS384", "HS512"}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    pg_host: str
    pg_port: int
    pg_database: str
    pg_user: str
    pg_password: str
    jwt_secret: SecretStr
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60
    jwt_refresh_expire_days: int = 30
    cookie_secure: bool = True

    redis_url: str

    behind_proxy: bool = False
    cors_allowed_origins: list[str] = []

    register_rate_limit: str = "5:3600"
    login_rate_limit: str = "10:900"
    resend_verification_rate_limit: str = "5:86400"
    refresh_rate_limit: str = "20:900"
    verify_email_rate_limit: str = "10:3600"
    api_key_request_rate_limit: str = "3:86400"
    api_key_retrieve_rate_limit: str = "10:3600"

    default_admin_email: str
    default_admin_password_hash: str
    default_admin_name: str
    default_admin_surname: str

    api_key_expire_days: int = 365

    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str
    app_base_url: str

    records_service_url: str
    records_service_api_key: SecretStr

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, v: SecretStr) -> SecretStr:
        if len(v.get_secret_value()) < 32:
            raise ValueError("jwt_secret must be at least 32 characters long")
        return v

    @field_validator("jwt_algorithm")
    @classmethod
    def validate_jwt_algorithm(cls, v: str) -> str:
        if v not in _ALLOWED_JWT_ALGORITHMS:
            raise ValueError(f"jwt_algorithm must be one of {_ALLOWED_JWT_ALGORITHMS}")
        return v

    @field_validator(
        "register_rate_limit",
        "login_rate_limit",
        "resend_verification_rate_limit",
        "refresh_rate_limit",
        "verify_email_rate_limit",
        "api_key_request_rate_limit",
        "api_key_retrieve_rate_limit",
    )
    @classmethod
    def validate_rate_limit(cls, v: str) -> str:
        try:
            limit, window = v.split(":")
            if int(limit) <= 0 or float(window) <= 0:
                raise ValueError
        except (ValueError, TypeError):
            raise ValueError(
                "rate limit must be in 'limit:window' format with positive integers (e.g. '5:3600')"
            )
        return v

    @property
    def database_url(self) -> str:
        return f"postgresql+psycopg://{self.pg_user}:{self.pg_password}@{self.pg_host}:{self.pg_port}/{self.pg_database}"

    @property
    def async_database_url(self) -> str:
        return f"postgresql+psycopg_async://{self.pg_user}:{self.pg_password}@{self.pg_host}:{self.pg_port}/{self.pg_database}"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
