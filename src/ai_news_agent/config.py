
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from pydantic import BaseModel, Field, SecretStr, field_validator


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


class Settings(BaseModel):
    """Central application configuration."""

    app_name: str = "AI News Digest Agent"
    app_env: str = "development"
    log_level: str = "INFO"

    primary_llm_provider: str = "gemini"
    fallback_llm_provider: str = "groq"

    gemini_api_key: SecretStr | None = None
    gemini_model: str | None = None

    groq_api_key: SecretStr | None = None
    groq_model: str | None = None

    news_lookback_days: int = Field(default=7, ge=1, le=30)
    max_stories: int = Field(default=10, ge=1, le=10)
    min_stories: int = Field(default=7, ge=1, le=10)

    report_format: str = "markdown"
    report_output_dir: str = "reports"

    @field_validator("primary_llm_provider", "fallback_llm_provider")
    @classmethod
    def validate_provider(cls, value: str) -> str:
        value = value.lower().strip()

        if value not in {"gemini", "groq"}:
            raise ValueError("Provider must be gemini or groq")

        return value

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        value = value.upper()

        if value not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("Invalid logging level")

        return value

    @field_validator("min_stories")
    @classmethod
    def validate_story_limits(cls, value: int, info) -> int:
        maximum = info.data.get("max_stories", 10)

        if value > maximum:
            raise ValueError("min_stories cannot exceed max_stories")

        return value


def get_settings() -> Settings:
    """Load and validate application settings."""

    return Settings(
        app_name=os.getenv("APP_NAME", "AI News Digest Agent"),
        app_env=os.getenv("APP_ENV", "development"),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        primary_llm_provider=os.getenv(
            "PRIMARY_LLM_PROVIDER", "gemini"
        ),
        fallback_llm_provider=os.getenv(
            "FALLBACK_LLM_PROVIDER", "groq"
        ),
        gemini_api_key=os.getenv("GEMINI_API_KEY") or None,
        gemini_model=os.getenv("GEMINI_MODEL") or None,
        groq_api_key=os.getenv("GROQ_API_KEY") or None,
        groq_model=os.getenv("GROQ_MODEL") or None,
        news_lookback_days=int(os.getenv("NEWS_LOOKBACK_DAYS", "7")),
        max_stories=int(os.getenv("MAX_STORIES", "10")),
        min_stories=int(os.getenv("MIN_STORIES", "7")),
        report_format=os.getenv("REPORT_FORMAT", "markdown"),
        report_output_dir=os.getenv(
            "REPORT_OUTPUT_DIR", "reports"
        ),
    )


def load_source_config() -> dict:
    """Load the news source configuration from YAML."""

    config_path = PROJECT_ROOT / "config" / "sources.yaml"

    if not config_path.exists():
        raise FileNotFoundError(
            f"Source configuration not found: {config_path}"
        )

    with config_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Source configuration must be a YAML mapping")

    return config
