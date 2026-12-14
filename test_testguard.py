import unittest

from testguard import verify_database_name


class DatabaseNameTests(unittest.TestCase):
    def test_exact_match(self):
        self.assertIsNone(verify_database_name("test_app", "test_app"))

    def test_mismatch(self):
        for actual in ("app", "test_app_backup", "TEST_APP", " test_app", "test_app "):
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                verify_database_name(actual, "test_app")

    def test_invalid_names(self):
        for invalid in ("", " \t\n", None, 42):
            for actual, expected in ((invalid, "test_app"), ("test_app", invalid), (invalid, invalid)):
                with self.subTest(actual=actual, expected=expected), self.assertRaises(ValueError):
                    verify_database_name(actual, expected)
