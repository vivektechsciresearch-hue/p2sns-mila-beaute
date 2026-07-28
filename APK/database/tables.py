"""
database/tables.py
-------------------
- create_tables(): creates all SQLite tables if they don't exist.
- seed_dummy_data(): inserts DUMMY starting data (Super Stockists,
  DBs, Products, and 2 sample entries) so the app is usable
  immediately without you typing anything in.

HOW TO ADD/CHANGE A TABLE:
Just edit the CREATE TABLE statement below and delete
`database/app.db` so it gets rebuilt fresh (SQLite won't
auto-migrate existing tables).

HOW TO REMOVE DUMMY DATA LATER:
Delete `database/app.db` and comment out the call to
seed_dummy_data() inside main.py, or use the "Reset All Data"
button in the app (screens/dashboard.py -> reset_service.py).
"""

import csv

from database.database import get_connection
from utils.helper import new_id
from utils.logger import log
from config import (
    STATUS_DRAFT,
    STATUS_SUBMITTED,
    SUPER_STOCKIST_CSV,
    DB_MASTER_CSV,
    PRODUCT_MASTER_CSV,
)


def create_tables():
    """Creates all tables used by the app (only if missing)."""
    conn = get_connection()
    cur = conn.cursor()

    # --- Super Stockist master ----------------------------------
    cur.execute("""
        CREATE TABLE IF NOT EXISTS super_stockists (
            id   TEXT PRIMARY KEY,
            name TEXT UNIQUE NOT NULL
        )
    """)

    # --- DB (Distributor) master, mapped to a Super Stockist -----
    cur.execute("""
        CREATE TABLE IF NOT EXISTS distributors (
            id     TEXT PRIMARY KEY,
            ss_id  TEXT NOT NULL,
            name   TEXT NOT NULL,
            FOREIGN KEY (ss_id) REFERENCES super_stockists (id)
        )
    """)

    # --- Product master -------------------------------------------
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id   TEXT PRIMARY KEY,
            code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL
        )
    """)

    # --- Entries (one row per SS + DB combination) ----------------
    cur.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id             TEXT PRIMARY KEY,
            ss_id          TEXT NOT NULL,
            ss_name        TEXT NOT NULL,
            db_id          TEXT NOT NULL,
            db_name        TEXT NOT NULL,
            status         TEXT NOT NULL,
            created_date   TEXT NOT NULL,
            modified_date  TEXT NOT NULL,
            UNIQUE (ss_id, db_id)
        )
    """)

    # --- Entry line items (one row per product per entry) ---------
    cur.execute("""
        CREATE TABLE IF NOT EXISTS entry_items (
            id             TEXT PRIMARY KEY,
            entry_id       TEXT NOT NULL,
            product_id     TEXT NOT NULL,
            product_code   TEXT NOT NULL,
            product_name   TEXT NOT NULL,
            sale_qty       REAL NOT NULL DEFAULT 0,
            sale_value     REAL NOT NULL DEFAULT 0,
            closing_qty    REAL NOT NULL DEFAULT 0,
            closing_value  REAL NOT NULL DEFAULT 0,
            UNIQUE (entry_id, product_id),
            FOREIGN KEY (entry_id) REFERENCES entries (id)
        )
    """)

    conn.commit()
    log.info("All tables verified/created")


def _table_is_empty(table_name: str) -> bool:
    conn = get_connection()
    cur = conn.execute(f"SELECT COUNT(*) as cnt FROM {table_name}")
    return cur.fetchone()["cnt"] == 0


def _load_master_csv_if_empty():
    """Loads Super Stockist / DB / Product masters from the CSV
    files in /masters if the tables are currently empty."""
    conn = get_connection()

    # --- Super Stockists ---
    if _table_is_empty("super_stockists"):
        with open(SUPER_STOCKIST_CSV, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                conn.execute(
                    "INSERT OR IGNORE INTO super_stockists (id, name) VALUES (?, ?)",
                    (row["id"], row["name"]),
                )
        log.info("Seeded super_stockists from CSV")

    # --- DBs (mapped to a Super Stockist) ---
    if _table_is_empty("distributors"):
        with open(DB_MASTER_CSV, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                conn.execute(
                    "INSERT OR IGNORE INTO distributors (id, ss_id, name) VALUES (?, ?, ?)",
                    (row["id"], row["ss_id"], row["name"]),
                )
        log.info("Seeded distributors from CSV")

    # --- Products ---
    if _table_is_empty("products"):
        with open(PRODUCT_MASTER_CSV, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                conn.execute(
                    "INSERT OR IGNORE INTO products (id, code, name) VALUES (?, ?, ?)",
                    (row["id"], row["code"], row["name"]),
                )
        log.info("Seeded products from CSV")

    conn.commit()


def seed_dummy_data():
    """
    Populates the database with DUMMY data so the app looks and
    behaves like the mock-up the moment you run it:
      - Master data (SS / DB / Products) from the CSV files.
      - 2 sample entries: "ABC Traders - Delhi DB" (Draft) and
        "ABC Traders - Faridabad DB" (Submitted), matching the
        numbers shown in the P2 SnS mock-up document.

    Safe to call every time the app starts -- it only inserts data
    if the relevant tables are currently empty.
    """
    create_tables()
    _load_master_csv_if_empty()

    conn = get_connection()

    if not _table_is_empty("entries"):
        # Dummy entries already exist -> don't duplicate them.
        return

    # Look up the "ABC Traders" SS and its two DBs from the master
    # data we just loaded, so IDs always match what's in the DB.
    ss_row = conn.execute(
        "SELECT id, name FROM super_stockists WHERE name = ?", ("ABC Traders",)
    ).fetchone()
    if not ss_row:
        log.error("Dummy seed skipped: 'ABC Traders' not found in masters")
        return

    delhi = conn.execute(
        "SELECT id, name FROM distributors WHERE ss_id = ? AND name = ?",
        (ss_row["id"], "Delhi"),
    ).fetchone()
    faridabad = conn.execute(
        "SELECT id, name FROM distributors WHERE ss_id = ? AND name = ?",
        (ss_row["id"], "Faridabad"),
    ).fetchone()

    products = conn.execute("SELECT id, code, name FROM products LIMIT 5").fetchall()

    from services.date_time import now_string  # local import avoids circular import

    now = now_string()

    def make_entry(db_row, status, qty_start, value_start):
        entry_id = new_id()
        conn.execute(
            """INSERT INTO entries
               (id, ss_id, ss_name, db_id, db_name, status, created_date, modified_date)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (entry_id, ss_row["id"], ss_row["name"], db_row["id"], db_row["name"],
             status, now, now),
        )
        # Add a couple of dummy line items with sample numbers.
        for i, p in enumerate(products[:3]):
            conn.execute(
                """INSERT INTO entry_items
                   (id, entry_id, product_id, product_code, product_name,
                    sale_qty, sale_value, closing_qty, closing_value)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (new_id(), entry_id, p["id"], p["code"], p["name"],
                 qty_start + i * 10, value_start + i * 1500,
                 (qty_start + i * 10) * 3, (value_start + i * 1500) * 3),
            )
        return entry_id

    if delhi:
        make_entry(delhi, STATUS_DRAFT, 80, 12500)
    if faridabad:
        make_entry(faridabad, STATUS_SUBMITTED, 60, 8800)

    conn.commit()
    log.info("Seeded 2 dummy entries (ABC Traders - Delhi / Faridabad)")
