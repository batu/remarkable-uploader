#!/usr/bin/env python3
"""
reMarkable Uploader Telegram Bot

Run with: uv run main.py
Or: python main.py (with activated venv)

Environment variables required:
- TELEGRAM_BOT_TOKEN: Bot token from @BotFather
- TELEGRAM_ALLOWED_USERS: Comma-separated user IDs

Optional:
- SETTINGS_PATH: Path to Google Drive settings.yaml (default: settings.yaml)
- LOG_LEVEL: Logging level (default: INFO)
"""

import logging
import os
import sys
from pathlib import Path

from dotenv import load_dotenv


def setup_logging() -> None:
    """Configure logging for production."""
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=getattr(logging, log_level, logging.INFO),
        handlers=[
            logging.StreamHandler(sys.stdout),
        ],
    )
    
    # Reduce noise from libraries
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("telegram").setLevel(logging.WARNING)


def main() -> None:
    """Main entry point."""
    # Load .env file if it exists
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        logging.info(f"Loaded environment from {env_path}")
    
    setup_logging()
    logger = logging.getLogger(__name__)
    
    # Validate required environment variables
    required_vars = ["TELEGRAM_BOT_TOKEN", "TELEGRAM_ALLOWED_USERS"]
    missing = [var for var in required_vars if not os.environ.get(var)]
    
    if missing:
        logger.error(f"Missing required environment variables: {', '.join(missing)}")
        sys.exit(1)
    
    # Import here to avoid import errors if dependencies are missing
    from remarkable_uploader.telegram import run_bot
    
    settings_path = os.environ.get("SETTINGS_PATH", "settings.yaml")
    
    logger.info("Starting reMarkable Uploader Bot...")
    logger.info(f"Settings path: {settings_path}")
    
    run_bot(settings_path=settings_path)


if __name__ == "__main__":
    main()
