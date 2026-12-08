
import unittest
from unittest.mock import patch

from domain_checker import check_domain


class TestDomainChecker(unittest.TestCase):

    @patch("domain_checker.socket.gethostbyname")
    def test_successful_dns_resolution(self, mock_dns):
        mock_dns.return_value = "142.251.223.238"

        with patch("builtins.print") as mock_print:
            check_domain("google.com")

        mock_dns.assert_called_once_with("google.com")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("DNS Resolution: Successful", printed_text)
        self.assertIn("142.251.223.238", printed_text)

    @patch("domain_checker.socket.gethostbyname")
    def test_failed_dns_resolution(self, mock_dns):
        import socket

        mock_dns.side_effect = socket.gaierror

        with patch("builtins.print") as mock_print:
            check_domain("invalid.example")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("DNS Resolution: Failed", printed_text)


if __name__ == "__main__":
    unittest.main()
