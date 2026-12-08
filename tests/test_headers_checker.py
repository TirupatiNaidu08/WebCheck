
import unittest
from unittest.mock import patch, Mock

from headers_checker import check_security_headers


class TestHeadersChecker(unittest.TestCase):

    @patch("headers_checker.requests.get")
    def test_security_headers_found(self, mock_get):

        mock_response = Mock()
        mock_response.status_code = 200

        mock_response.headers = {
            "Content-Security-Policy": "default-src 'self'",
            "Strict-Transport-Security": "max-age=31536000",
            "X-Content-Type-Options": "nosniff",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            "Permissions-Policy": "camera=()",
            "X-Frame-Options": "DENY"
        }

        mock_get.return_value = mock_response

        with patch("builtins.print") as mock_print:
            check_security_headers("https://example.com")

        mock_get.assert_called_once_with(
            "https://example.com",
            timeout=15
        )

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("Headers found:", printed_text)
        self.assertIn("100%", printed_text)

    @patch("headers_checker.requests.get")
    def test_security_headers_missing(self, mock_get):

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.headers = {}

        mock_get.return_value = mock_response

        with patch("builtins.print") as mock_print:
            check_security_headers("https://example.com")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("Headers missing:", printed_text)
        self.assertIn("0%", printed_text)


if __name__ == "__main__":
    unittest.main()
