"""
test/test_validation.py
-------------------------
Tests for services/validation.py -- the numeric input and
blank-row rules from the spec. Run with:
    python -m unittest test.test_validation
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.validation import validate_row_numeric, is_row_blank, has_duplicate_products


class TestValidation(unittest.TestCase):

    def test_valid_numeric_row(self):
        valid, msg = validate_row_numeric("10", "1500", "30", "4500")
        self.assertTrue(valid)

    def test_invalid_numeric_row(self):
        valid, msg = validate_row_numeric("abc", "1500", "30", "4500")
        self.assertFalse(valid)
        self.assertIn("Sale Qty", msg)

    def test_blank_fields_are_valid(self):
        valid, msg = validate_row_numeric("", "", "", "")
        self.assertTrue(valid)

    def test_row_is_blank(self):
        self.assertTrue(is_row_blank("", "", "", ""))
        self.assertFalse(is_row_blank("5", "", "", ""))

    def test_duplicate_products_detected(self):
        self.assertTrue(has_duplicate_products(["p1", "p2", "p1"]))
        self.assertFalse(has_duplicate_products(["p1", "p2", "p3"]))


if __name__ == "__main__":
    unittest.main()
