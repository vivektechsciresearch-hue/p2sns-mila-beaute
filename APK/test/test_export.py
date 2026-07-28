"""
test/test_export.py
---------------------
Tests that CSV export produces a real file with the expected header
row. Run with:
    python -m unittest test.test_export
"""

import unittest
import os
import sys
import csv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config
config.DATABASE_PATH = os.path.join(config.BASE_DIR, "database", "test_app_export.db")
config.EXPORT_CSV_DIR = os.path.join(config.BASE_DIR, "exports", "test_csv")

from database.database import get_connection, close_connection
from database.tables import create_tables, seed_dummy_data
from services.csv_export import generate_csv
from utils.constants import CSV_COLUMNS


class TestCsvExport(unittest.TestCase):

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

    def test_csv_file_created_with_header(self):
        path = generate_csv(filename="test_export.csv")
        self.assertTrue(os.path.exists(path))

        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            self.assertEqual(header, CSV_COLUMNS)

        os.remove(path)


if __name__ == "__main__":
    unittest.main()
