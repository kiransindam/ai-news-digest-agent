
from ai_news_agent.config import (
    Settings,
    get_settings,
    load_source_config,
)
from ai_news_agent.logger import setup_logger


def test_settings_load_successfully():
    settings = get_settings()

    assert settings.app_name == "AI News Digest Agent"
    assert settings.primary_llm_provider == "gemini"
    assert settings.fallback_llm_provider == "groq"


def test_story_limits():
    settings = Settings(
        max_stories=10,
        min_stories=7,
    )

    assert settings.max_stories == 10
    assert settings.min_stories == 7


def test_invalid_provider_rejected():
    try:
        Settings(primary_llm_provider="invalid")
    except ValueError:
        assert True
    else:
        assert False, "Invalid provider should be rejected"


def test_invalid_story_limits_rejected():
    try:
        Settings(
            max_stories=5,
            min_stories=7,
        )
    except ValueError:
        assert True
    else:
        assert False, "Invalid story limits should be rejected"


def test_source_configuration():
    config = load_source_config()

    assert "youtube" in config
    assert "hackernews" in config
    assert "huggingface" in config


def test_logger_initialization():
    logger = setup_logger(
        name="test_agent",
        level="INFO",
    )

    assert logger.name == "test_agent"
    assert logger.level > 0
