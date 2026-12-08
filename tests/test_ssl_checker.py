
import unittest
import socket
from unittest.mock import patch, Mock, MagicMock

from ssl_checker import check_ssl_certificate


class TestSSLChecker(unittest.TestCase):

    @patch("ssl_checker.socket.create_connection")
    @patch("ssl_checker.ssl.create_default_context")
    def test_successful_ssl_connection(self, mock_context, mock_connection):

        mock_certificate = {
            "issuer": ((("organizationName", "Test Certificate Authority"),),),
            "notAfter": "Dec 31 23:59:59 2030 GMT"
        }

        # Simulate the SSL certificate
        mock_secure_socket = Mock()
        mock_secure_socket.getpeercert.return_value = mock_certificate

        # Simulate the SSL context manager
        mock_secure_context = MagicMock()
        mock_secure_context.__enter__.return_value = mock_secure_socket

        # Simulate the SSL context
        mock_context_instance = Mock()
        mock_context_instance.wrap_socket.return_value = mock_secure_context
        mock_context.return_value = mock_context_instance

        # Simulate the TCP connection context manager
        mock_connection_context = MagicMock()
        mock_connection_context.__enter__.return_value = Mock()
        mock_connection.return_value = mock_connection_context

        with patch("builtins.print") as mock_print:
            check_ssl_certificate("example.com")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("SSL Connection: Successful", printed_text)
        self.assertIn("Certificate Status: Valid", printed_text)

    @patch("ssl_checker.socket.create_connection")
    def test_ssl_connection_failure(self, mock_connection):

        mock_connection.side_effect = socket.timeout(
            "Connection timed out"
        )

        with patch("builtins.print") as mock_print:
            check_ssl_certificate("example.com")

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("SSL Check Failed:", printed_text)


if __name__ == "__main__":
    unittest.main()
