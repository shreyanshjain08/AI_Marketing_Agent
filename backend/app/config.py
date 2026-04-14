from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables / .env file.
    See .env.example for all available options.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )

    # ── LLM Provider: "gemini", "groq", or "ollama" ──────────────────────
    LLM_PROVIDER: str = "groq"

    # ── Gemini ────────────────────────────────────────────────────────────
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash"

    # ── Groq ──────────────────────────────────────────────────────────────
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.3-70b-versatile"

    # ── Ollama (local fallback) ───────────────────────────────────────────
    OLLAMA_MODEL: str = "llama3.1:8b"
    OLLAMA_BASE_URL: str = "http://host.docker.internal:11434"

    # ── Twilio WhatsApp ───────────────────────────────────────────────────
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_WHATSAPP_NUMBER: str = "whatsapp:+14155238886"  # Twilio Sandbox default
    TWILIO_WEBHOOK_URL: str = ""  # Your public webhook URL

    # ── Database ─────────────────────────────────────────────────────────
    DATABASE_URL: str = "sqlite:///./marketing.db"

    # ── Security ─────────────────────────────────────────────────────────
    SECRET_KEY: str = "change-this-in-production"

    # ── App ──────────────────────────────────────────────────────────────
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"

    # ── CORS ─────────────────────────────────────────────────────────────
    CORS_ORIGINS: str = "http://localhost:5173"

    # ── Rate Limiting ─────────────────────────────────────────────────────
    RATE_LIMIT_GENERATE: str = "5/minute"
    RATE_LIMIT_DEFAULT: str = "60/minute"

    @property
    def cors_origins_list(self) -> List[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",")]

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT.lower() == "production"


settings = Settings()
