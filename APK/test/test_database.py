"""
test/test_database.py
-----------------------
Basic sanity tests for the database layer. Run with:
    python -m unittest test.test_database

These use a throwaway in-memory-style test DB path so they never
touch your real database/app.db with dummy/test rows.
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config
# Point the app at a temporary test database BEFORE importing modules
# that call get_connection(), so real data is never touched.
config.DATABASE_PATH = os.path.join(config.BASE_DIR, "database", "test_app.db")

from database.database import get_connection, close_connection
from database.tables import create_tables, seed_dummy_data
from models.entry import get_all_entries, get_dashboard_summary


class TestDatabase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        if os.path.exists(config.DATABASE_PATH):
            os.remove(config.DATABASE_PATH)
        create_tables()
        seed_dummy_data()

    @classmethod
    def tearDownClass(cls):
        close_connection()
        if os.path.exists(config.DATABASE_PATH):
            os.remove(config.DATABASE_PATH)

    def test_tables_created(self):
        conn = get_connection()
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
        table_names = {row["name"] for row in tables}
        expected = {"super_stockists", "distributors", "products", "entries", "entry_items"}
        self.assertTrue(expected.issubset(table_names))

    def test_dummy_entries_seeded(self):
        entries = get_all_entries()
        self.assertGreaterEqual(len(entries), 2)

    def test_dashboard_summary_has_keys(self):
        summary = get_dashboard_summary()
        for key in ["total_ss", "total_db", "total_products",
                    "total_sale_qty", "total_sale_value",
                    "total_closing_qty", "total_closing_value"]:
            self.assertIn(key, summary)


if __name__ == "__main__":
    unittest.main()
