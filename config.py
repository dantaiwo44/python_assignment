from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

# Get the absolute path to the .env file (parent of app directory)
env_file_path = ".env"

class Settings(BaseSettings):
    DATABASE_HOSTNAME: str
    DATABASE_PORT: str
    DATABASE_PASSWORD: str
    DATABASE_NAME: str
    DATABASE_USERNAME: str

    model_config = SettingsConfigDict(env_file=str(env_file_path),
                                      env_file_encoding='utf-8')
settings = Settings()