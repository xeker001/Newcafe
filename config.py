from pathlib import Path
import os

from dotenv import load_dotenv
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


def parse_admin_ids(value: str) -> set[int]:
    result: set[int] = set()
    for item in value.split(","):
        item = item.strip()
        if item:
            try:
                result.add(int(item))
            except ValueError:
                pass
    return result


class Settings:
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    admin_ids = parse_admin_ids(os.getenv("ADMIN_IDS", ""))
    admin_api_token = os.getenv("ADMIN_API_TOKEN", "").strip()
    database_url = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./afiyaa.db").strip()
    mini_app_url = os.getenv("MINI_APP_URL", "").strip()
    contact_username = os.getenv("CONTACT_USERNAME", "afiyaa_support").strip().lstrip("@")
    low_stock_threshold = int(os.getenv("LOW_STOCK_THRESHOLD", "5"))
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    base_dir = BASE_DIR


settings = Settings()
