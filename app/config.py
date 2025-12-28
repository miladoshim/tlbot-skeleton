import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN invalid")

ADMIN_IDS = os.getenv("ADMIN_IDS", "")

DB_PATH = os.getenv("DB_PATH", 'database.sqlite3')