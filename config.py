import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "9062749111:AAHvucxUaYOEocjyM72L_NApp7m8QFDQqaA")
OWNER_ID = int(os.getenv("OWNER_ID", "7130495304"))

_raw_admins = os.getenv("ADMIN_IDS", "7130495304,7898795253,2063143631")
ADMIN_IDS = {int(x.strip()) for x in _raw_admins.split(",") if x.strip().isdigit()}
ADMIN_IDS.add(OWNER_ID)

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./data/ice_dynasty.db")
SNAPSHOT_DIR = os.getenv("SNAPSHOT_DIR", "./data/snapshots")
