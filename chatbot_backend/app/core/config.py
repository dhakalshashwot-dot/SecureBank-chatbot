# app/core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OLLAMA_URL: str      = "http://localhost:11434"
    OLLAMA_MODEL: str    = "llama3.2"
    BOT_NAME: str        = "SupportBot"
    CONTEXT_DOMAIN: str  = "customer support"
    MAX_TOKENS: int      = 250
    TEMPERATURE: float   = 0.1
    MAX_HISTORY: int     = 10
    ADMIN_KEY: str       = "change-me"

    class Config:
        env_file = ".env"

settings = Settings()
