from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "finance.db"

SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"