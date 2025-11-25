import os
from pydantic_settings import BaseSettings
import os
from dotenv import load_dotenv

class Settings(BaseSettings):
    # DB_USER: str = "arshad"
    # DB_PASSWORD: str = "KldkhhmS%23392"
    # DB_PASSWORD1: str = "KldkhhmS#392"
    # DB_HOST: str = "159.223.92.152"
    # DB_NAME: str = "airline_service"
    # DB_PORT: int = 3306

    # DB_USER: str = "arshad"
    # DB_PASSWORD: str = "KldkhhmS%23392"
    # DB_PASSWORD1: str = "KldkhhmS#392"
    # DB_HOST: str = "159.223.92.152"
    # DB_NAME: str = "airline_service"
    # DB_PORT: int = 3306

    # KAFKA_BROKER_URL: str = 'kafka:9092'
    # KAFKA_TOPIC: str = 'gst_logging'
    # KAFKA_USERNAME: str = 'arshad'
    # KAFKA_PASSWORD: str = 'KldkhhmS392'

    DB_USER: str = os.getenv("DB_USER","arshad")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD","KldkhhmS%23392")
    DB_PASSWORD1: str = os.getenv("DB_PASSWORD1","KldkhhmS#392")
    DB_HOST: str = os.getenv("DB_HOST","159.223.92.152")
    DB_NAME: str = os.getenv("DB_NAME", "airline_service")
    DB_PORT: int = os.getenv("DB_PORT",3306)

    KAFKA_BROKER_URL: str = os.getenv("KAFKA_BROKER_URL",'kafka:9092')
    KAFKA_TOPIC: str = os.getenv("KAFKA_TOPIC",'gst_logging')
    KAFKA_USERNAME: str = os.getenv("KAFKA_USERNAME",'arshad')
    KAFKA_PASSWORD: str = os.getenv("KAFKA_PASSWORD",'KldkhhmS392')

    class Config:
        env_file = ".env"

settings = Settings()