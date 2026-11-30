import logging
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def parse_admin_ids(value: str) -> set[int]:
    return {int(item.strip()) for item in value.split(",") if item.strip().isdigit()}


class Settings:
    bot_token: str = os.getenv("BOT_TOKEN", "")
    admin_ids: set[int] = parse_admin_ids(os.getenv("ADMIN_IDS", ""))
    database_url: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///afiyaa.db")
    log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()
    base_dir: Path = Path(__file__).resolve().parent


settings = Settings()
if not settings.bot_token:
    logging.getLogger(__name__).warning("BOT_TOKEN is not configured")
