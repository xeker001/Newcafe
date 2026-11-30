import logging
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

def parse_admin_ids(value):
    ids=set()
    for item in value.split(","):
        try:
            if item.strip(): ids.add(int(item.strip()))
        except ValueError:
            logging.getLogger(__name__).warning("ADMIN_IDS ichida yaroqsiz qiymat bor")
    return ids

class Settings:
    bot_token=os.getenv("BOT_TOKEN", "").strip()
    admin_ids=parse_admin_ids(os.getenv("ADMIN_IDS", ""))
    database_url=os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./afiyaa.db").strip()
    log_level=os.getenv("LOG_LEVEL", "INFO").upper()
    contact_username=os.getenv("CONTACT_USERNAME", "").strip().lstrip("@")
    low_stock_threshold=int(os.getenv("LOW_STOCK_THRESHOLD", "5"))
    base_dir=Path(__file__).resolve().parent
settings=Settings()
