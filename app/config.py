import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_USER: str = "arshad"
    DB_PASSWORD: str = "KldkhhmS%23392"
    DB_HOST: str = "152.42.240.8"
    DB_NAME: str = "airline_service"
    DB_PORT: int = 3306

    class Config:
        env_file = ".env"

settings = Settings()