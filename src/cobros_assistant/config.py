from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Lee variables de entorno y el archivo .env. Equivale a un config tipado con zod + dotenv."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    claude_model: str = "claude-opus-5-5"
    max_tokens: int = 1024


settings = Settings()
