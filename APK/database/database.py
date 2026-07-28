"""
database/database.py
---------------------
Handles the raw SQLite connection.

WHY A SEPARATE FILE:
Every other file that needs the database (models, services) imports
`get_connection()` from here instead of opening its own connection.
This keeps a single point of control if you ever want to switch to
a different database engine later.
"""

import sqlite3
import os

from config import DATABASE_PATH
from utils.logger import log

# Module-level connection object (created once, reused everywhere).
_connection = None


def get_connection() -> sqlite3.Connection:
    """
    Returns a live SQLite connection, creating one (and the database
    file / folder) if it doesn't exist yet.
    """
    global _connection

    if _connection is None:
        os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
        _connection = sqlite3.connect(DATABASE_PATH)
        # Return rows as dict-like objects instead of plain tuples,
        # so we can do row["column_name"] in models/services.
        _connection.row_factory = sqlite3.Row
        # Enforce foreign key constraints (off by default in SQLite).
        _connection.execute("PRAGMA foreign_keys = ON")
        log.info(f"Connected to database at {DATABASE_PATH}")

    return _connection


def close_connection():
    """Closes the DB connection cleanly (call on app exit)."""
    global _connection
    if _connection is not None:
        _connection.close()
        _connection = None
        log.info("Database connection closed")
