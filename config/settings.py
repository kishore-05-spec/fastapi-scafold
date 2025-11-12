import secrets
from collections.abc import Sequence
from typing import Annotated, Literal

from pydantic import AnyUrl, BeforeValidator, PostgresDsn, model_validator
from pydantic_core import MultiHostUrl
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing_extensions import Self


def parse_cors(v: list[str] | str) -> list[str] | str:
    if isinstance(v, str) and not v.startswith("["):
        return [i.strip() for i in v.split(",")]

    assert isinstance(v, list | str), "Unexpected type received"
    return v


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_ignore_empty=True, extra="ignore"
    )
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = secrets.token_urlsafe(32)

    ENVIRONMENT: Literal["dev", "uat", "production"] = "dev"

    BACKEND_CORS_ORIGINS: Annotated[
        list[AnyUrl] | Sequence[str] | str, BeforeValidator(parse_cors)
    ] = []

    @property
    def ALLOWED_CORS_ORIGINS(self) -> list[str]:
        return [str(origin).rstrip("/") for origin in self.BACKEND_CORS_ORIGINS]

    PROJECT_NAME: str = "Fastapi Cookie Cutter"

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = ""
    POSTGRES_DB: str = "sample"
    DEFAULT_DB_SCHEMA: str = "app"

    AZURE_BLOB_CONNECTION_STRING: str = "test"
    KEYCLOAK_PUBLIC_KEY: str = "test"
    BYPASS_AUTH_SIG_CHECK: bool = False

    SQL_QUERY_LOGGING: bool = False

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> PostgresDsn:
        db_url = MultiHostUrl.build(
            scheme="postgresql+psycopg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            path=self.POSTGRES_DB,
        )
        return PostgresDsn(db_url)

    def _check_default_secret(self, var_name: str, value: str | None) -> None:
        if value == "":
            message = f'The value of {var_name} is "", please provide valid credential.'
            raise ValueError(message)

    @model_validator(mode="after")
    def _enforce_non_default_secrets(self) -> Self:
        self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
        self._check_default_secret("POSTGRES_PASSWORD", self.POSTGRES_PASSWORD)
        self._check_default_secret(
            "AZURE_BLOB_CONNECTION_STRING", self.AZURE_BLOB_CONNECTION_STRING
        )
        self._check_default_secret("KEYCLOAK_PUBLIC_KEY", self.KEYCLOAK_PUBLIC_KEY)
        return self


settings = Settings()
