
from ai_news_agent.config import (
    get_settings,
    load_source_config,
)
from ai_news_agent.logger import setup_logger


def main() -> None:
    """Application entry point."""

    settings = get_settings()

    logger = setup_logger(
        name="ai_news_agent",
        level=settings.log_level,
    )

    try:
        logger.info("=" * 55)
        logger.info("Starting %s", settings.app_name)
        logger.info("Environment: %s", settings.app_env)

        # Load source configuration
        source_config = load_source_config()

        enabled_sources = [
            source
            for source, configuration in source_config.items()
            if isinstance(configuration, dict)
            and configuration.get("enabled") is True
        ]

        logger.info(
            "Configured sources: %s",
            ", ".join(enabled_sources),
        )

        logger.info(
            "Primary LLM provider: %s",
            settings.primary_llm_provider,
        )

        logger.info(
            "Fallback LLM provider: %s",
            settings.fallback_llm_provider,
        )

        logger.info(
            "News lookback window: %s days",
            settings.news_lookback_days,
        )

        logger.info(
            "Maximum stories: %s",
            settings.max_stories,
        )

        logger.info("Milestone 1 setup completed successfully.")
        logger.info("=" * 55)

    except Exception:
        logger.exception("Application startup failed")
        raise


if __name__ == "__main__":
    main()
