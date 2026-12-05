from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    DATABASE_URL: str = "sqlite:///./run_eventpayment.db"
    POSTGRES_USER: str = "runflow"
    POSTGRES_PASSWORD: str = "runflow_secret"
    POSTGRES_DB: str = "runflow_db"

    PRICE_5K_COP: int = 30_000
    PRICE_10K_COP: int = 45_000

    APP_ENV: str = "development"
    CORS_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000"

    N8N_REGISTRATION_WEBHOOK_URL: str | None = None
    N8N_WEBHOOK_SECRET: str | None = None

    @property
    def cors_origins_list(self) -> list[str]:
        return [
            origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()
        ]


settings = Settings()
