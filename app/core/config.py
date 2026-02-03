from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    MAX_OPERATION_LEVEL: int
    DATABASE_NAME: str
    DATABASE_ADDRESS: str
    DATABASE_PASSWORD: str
    DATABASE_USER: str
    CORS_ORIGINS: List[str]
    CORS_HEADERS: List[str]
    DEBUG: bool
    PROJECT_HOST: str
    PROJECT_PORT: int
    API_KEY: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()