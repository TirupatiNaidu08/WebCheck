
import unittest
from unittest.mock import patch, Mock

from https_checker import check_https


class TestHTTPSChecker(unittest.TestCase):

    @patch("https_checker.requests.get")
    def test_successful_https_connection(self, mock_get):

        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        with patch("builtins.print") as mock_print:
            check_https("https://google.com")

        mock_get.assert_called_once_with(
            "https://google.com",
            timeout=10
        )

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("HTTPS Status: ENABLED", printed_text)
        self.assertIn("200", printed_text)

    @patch("https_checker.requests.get")
    def test_http_url_not_enabled(self, mock_get):

        with patch("builtins.print") as mock_print:
            check_https("http://google.com")

        mock_get.assert_not_called()

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("HTTPS Status: NOT ENABLED", printed_text)

    @patch("https_checker.requests.get")
    def test_connection_error(self, mock_get):

        import requests

        mock_get.side_effect = requests.exceptions.ConnectionError(
            "Connection failed"
        )

        with patch("builtins.print") as mock_print:
            check_https("https://invalid.example")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("Connection Error:", printed_text)


if __name__ == "__main__":
    unittest.main()
