import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # DB_USER: str = "arshad"
    # DB_PASSWORD: str = "KldkhhmS%23392"
    # DB_PASSWORD1: str = "KldkhhmS#392"
    # DB_HOST: str = "159.223.92.152"
    # DB_NAME: str = "airline_service"
    # DB_PORT: int = 3306

    DB_USER: str = "arshad"
    DB_PASSWORD: str = "KldkhhmS%23392"
    DB_PASSWORD1: str = "KldkhhmS#392"
    DB_HOST: str = "159.223.92.152"
    DB_NAME: str = "airline_service"
    DB_PORT: int = 3306

    KAFKA_BROKER_URL: str = 'kafka:9092'
    KAFKA_TOPIC: str = 'gst_logging'
    KAFKA_USERNAME: str = 'arshad'
    KAFKA_PASSWORD: str = 'KldkhhmS392'

    class Config:
        env_file = ".env"

settings = Settings()