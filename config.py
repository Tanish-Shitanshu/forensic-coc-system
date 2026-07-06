"""
Central configuration for the Forensic CoC System.

All environment variables and tunable constants live here.
Import this module instead of calling os.getenv() directly in engine files.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── Database ──────────────────────────────────────────────────────────────────
DB_HOST: str = os.getenv("DB_HOST", "localhost")
DB_USER: str = os.getenv("DB_USER", "root")
DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
DB_NAME: str = os.getenv("DB_NAME", "forensic_db")

# ── App metadata ──────────────────────────────────────────────────────────────
APP_TITLE: str = "Forensic Evidence & Chain of Custody System"
APP_ICON: str = "🔒"

# ── Evidence ID format ────────────────────────────────────────────────────────
# Expected pattern: EV-YYYY-NNN  (e.g. EV-2026-001)
EVIDENCE_ID_PATTERN: str = r"^EV-\d{4}-\d{3,6}$"

# ── Hash algorithm ────────────────────────────────────────────────────────────
HASH_ALGORITHM: str = "sha256"

# ── PDF report ────────────────────────────────────────────────────────────────
PDF_OUTPUT_DIR: str = os.getenv("PDF_OUTPUT_DIR", "reports")


def get_db_connection(database: str = DB_NAME):
    """
    Single shared factory for MySQL connections.

    All modules (db_manager, init_db, upgrade_db) import this instead of
    duplicating connection logic. Pass database=None to connect without
    selecting a schema (needed when creating the DB for the first time).
    """
    import mysql.connector  # local import keeps startup fast when DB is unused

    kwargs: dict = {
        "host": DB_HOST,
        "user": DB_USER,
        "password": DB_PASSWORD,
    }
    if database:
        kwargs["database"] = database

    return mysql.connector.connect(**kwargs)
