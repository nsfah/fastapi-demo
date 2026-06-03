from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    basic_auth_username: str = "admin"
    basic_auth_password: str = "secret"

    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    postgres_db: str = "fastapi_demo"
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()
