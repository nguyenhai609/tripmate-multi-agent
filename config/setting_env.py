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
    llm_gateway_api_key: str
    llm_gateway_base_url: str = "http://localhost:4000/v1"
    llm_gateway_model: str = "travel-smart"
    llm_temperature: float = 0.2
    llm_timeout_seconds: int = 90
    llm_max_retries: int = 0
    keycloak_url: str = "http://localhost:8181"
    realm_name: str = "TripMate-AI"
    keycloak_client_id: str = "tripmate-web"
    keycloak_audience: str = "tripmate-api"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
@lru_cache
def get_settings() -> Settings:
    return Settings()