from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn

class Settings(BaseSettings):
    google_api_key: str
    groq_api_key: str
    tavily_api_key: str
    database_url: PostgresDsn
    langsmith_tracing: str = "true"
    langsmith_endpoint: str = "https://aws.smith.langchain.com"
    langsmith_api_key: str
    langsmith_project: str = "TripMate-AI"
    default_origin_iata: str = "VN"
    aviationstack_api_key: str
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
@lru_cache
def get_settings() -> Settings:
    return Settings()