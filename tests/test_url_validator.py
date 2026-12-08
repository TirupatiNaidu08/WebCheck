
import unittest

from url_validator import validate_website


class TestURLValidator(unittest.TestCase):

    def test_valid_domain(self):
        valid, result = validate_website("google.com")

        self.assertTrue(valid)
        self.assertEqual(result, "https://google.com")

    def test_valid_https_url(self):
        valid, result = validate_website("https://google.com")

        self.assertTrue(valid)
        self.assertEqual(result, "https://google.com")

    def test_valid_http_url(self):
        valid, result = validate_website("http://example.org")

        self.assertTrue(valid)
        self.assertEqual(result, "http://example.org")

    def test_empty_input(self):
        valid, message = validate_website("")

        self.assertFalse(valid)
        self.assertIn("empty", message.lower())

    def test_input_with_spaces(self):
        valid, message = validate_website("hello world")

        self.assertFalse(valid)

    def test_incomplete_url(self):
        valid, message = validate_website("https://")

        self.assertFalse(valid)

    def test_incomplete_domain(self):
        valid, message = validate_website("google")

        self.assertFalse(valid)

    def test_invalid_domain_format(self):
        valid, message = validate_website("-example.com")

        self.assertFalse(valid)


if __name__ == "__main__":
    unittest.main()
