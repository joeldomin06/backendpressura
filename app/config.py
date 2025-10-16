"""App Config"""
from os import path
from functools import lru_cache
from pydantic_settings import BaseSettings,SettingsConfigDict

DOTENV = path.join(path.dirname(__file__), ".env")

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=DOTENV,env_file_encoding='utf-8')
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

@lru_cache
def get_settings():
    return Settings()