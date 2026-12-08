import unittest
from unittest.mock import call
from unittest.mock import patch

import webcheck


class TestWebCheck(unittest.TestCase):

    @patch("builtins.input", return_value="6")
    @patch("builtins.print")
    def test_exit_application(self, mock_print, mock_input):
        webcheck.main()

        mock_print.assert_any_call("Thank you for using WebCheck!")

    @patch("builtins.input", side_effect=["invalid", "6"])
    @patch("builtins.print")
    def test_invalid_menu_option(self, mock_print, mock_input):
        webcheck.main()

        mock_print.assert_any_call(
            "Invalid option. Please select 1-6."
        )

    @patch("builtins.input", side_effect=["7", "6"])
    @patch("builtins.print")
    def test_out_of_range_menu_option(self, mock_print, mock_input):
        webcheck.main()

        mock_print.assert_any_call(
            "Invalid option. Please select 1-6."
        )


    @patch("builtins.input", side_effect=["1", "invalid website", "6"])
    @patch("builtins.print")
    def test_invalid_website_input(self, mock_print, mock_input):
        webcheck.main()

        mock_print.assert_any_call(
            "\nInvalid website:",
            "Website address cannot contain spaces."
        )

    @patch("builtins.input", side_effect=["1", "", "6"])
    @patch("builtins.print")
    def test_empty_website_input(self, mock_print, mock_input):
        webcheck.main()

        mock_print.assert_any_call(
            "\nInvalid website:",
            "Website address cannot be empty."
        )

    @patch("webcheck.check_https")
    @patch("builtins.input", side_effect=["1", "google.com", "6"])
    @patch("builtins.print")
    def test_https_checker_integration(
        self, mock_print, mock_input, mock_https
    ):
        webcheck.main()

        mock_https.assert_called_once_with(
            "https://google.com"
        )

    @patch("webcheck.check_security_headers")
    @patch("builtins.input", side_effect=["2", "google.com", "6"])
    @patch("builtins.print")
    def test_security_headers_integration(
        self, mock_print, mock_input, mock_headers
    ):
        webcheck.main()

        mock_headers.assert_called_once_with(
            "https://google.com"
        )

    @patch("webcheck.check_ssl_certificate")
    @patch("builtins.input", side_effect=["3", "google.com", "6"])
    @patch("builtins.print")
    def test_ssl_checker_integration(
        self, mock_print, mock_input, mock_ssl
    ):
        webcheck.main()

        mock_ssl.assert_called_once_with("google.com")

    @patch("webcheck.check_domain")
    @patch("builtins.input", side_effect=["4", "google.com", "6"])
    @patch("builtins.print")
    def test_domain_checker_integration(
        self, mock_print, mock_input, mock_domain
    ):
        webcheck.main()

        mock_domain.assert_called_once_with("google.com")

    @patch("webcheck.generate_report")
    @patch("webcheck.check_ssl_certificate")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_https")
    @patch("webcheck.check_domain")
    @patch("builtins.input", side_effect=["5", "google.com", "6"])
    @patch("builtins.print")
    def test_complete_security_scan(
        self,
        mock_print,
        mock_input,
        mock_domain,
        mock_https,
        mock_headers,
        mock_ssl,
        mock_report
    ):
        mock_domain.return_value = {"domain": "google.com"}
        mock_https.return_value = {"https_status": "Enabled"}
        mock_headers.return_value = {"coverage_percentage": 80}
        mock_ssl.return_value = {"certificate_status": "Valid"}

        webcheck.main()

        mock_domain.assert_called_once_with("google.com")
        mock_https.assert_called_once_with("https://google.com")
        mock_headers.assert_called_once_with("https://google.com")
        mock_ssl.assert_called_once_with("google.com")

        mock_report.assert_called_once()

        report_results = mock_report.call_args.args[0]

        self.assertIn("domain", report_results)
        self.assertIn("https", report_results)
        self.assertIn("security_headers", report_results)
        self.assertIn("ssl", report_results)

    @patch("webcheck.generate_report")
    @patch("webcheck.check_ssl_certificate")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_https")
    @patch("webcheck.check_domain")
    @patch("builtins.input", side_effect=["5", "http://example.com", "6"])
    @patch("builtins.print")
    def test_complete_scan_without_https(
        self,
        mock_print,
        mock_input,
        mock_domain,
        mock_https,
        mock_headers,
        mock_ssl,
        mock_report
    ):
        mock_domain.return_value = {"domain": "example.com"}
        mock_https.return_value = {"https_status": "Not Enabled"}
        mock_headers.return_value = {"coverage_percentage": 50}

        webcheck.main()

        mock_ssl.assert_not_called()
        mock_report.assert_called_once()

        report_results = mock_report.call_args.args[0]

        self.assertEqual(
            report_results["ssl"]["ssl_connection"],
            "Not Checked"
        )

    @patch("webcheck.check_domain")
    @patch("webcheck.check_https")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_ssl_certificate")
    @patch("builtins.input", side_effect=["9", "6"])
    @patch("builtins.print")
    def test_invalid_option_does_not_run_checkers(
        self,
        mock_print,
        mock_input,
        mock_ssl,
        mock_headers,
        mock_https,
        mock_domain
    ):
        webcheck.main()

        mock_domain.assert_not_called()
        mock_https.assert_not_called()
        mock_headers.assert_not_called()
        mock_ssl.assert_not_called()

    @patch("webcheck.generate_report")
    @patch("webcheck.check_ssl_certificate")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_https")
    @patch("webcheck.check_domain")
    @patch("builtins.input", side_effect=["5", "google.com", "6"])
    @patch("builtins.print")
    def test_report_contains_all_scan_results(
        self,
        mock_print,
        mock_input,
        mock_domain,
        mock_https,
        mock_headers,
        mock_ssl,
        mock_report
    ):
        mock_domain.return_value = {"domain": "google.com"}
        mock_https.return_value = {"https_status": "Enabled"}
        mock_headers.return_value = {"coverage_percentage": 90}
        mock_ssl.return_value = {"certificate_status": "Valid"}

        webcheck.main()

        results = mock_report.call_args.args[0]

        self.assertEqual(results["domain"], {"domain": "google.com"})
        self.assertEqual(results["https"], {"https_status": "Enabled"})
        self.assertEqual(
            results["security_headers"],
            {"coverage_percentage": 90}
        )
        self.assertEqual(results["ssl"], {"certificate_status": "Valid"})

    @patch("webcheck.check_domain")
    @patch("webcheck.check_https")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_ssl_certificate")
    @patch("builtins.input", side_effect=["1", "invalid website", "6"])
    @patch("builtins.print")
    def test_invalid_url_does_not_run_checkers(
        self,
        mock_print,
        mock_input,
        mock_ssl,
        mock_headers,
        mock_https,
        mock_domain
    ):
        webcheck.main()

        mock_domain.assert_not_called()
        mock_https.assert_not_called()
        mock_headers.assert_not_called()
        mock_ssl.assert_not_called()

    @patch("webcheck.generate_report")
    @patch("webcheck.check_ssl_certificate")
    @patch("webcheck.check_security_headers")
    @patch("webcheck.check_https")
    @patch("webcheck.check_domain")
    @patch("builtins.input", side_effect=["5", "google.com", "6"])
    @patch("builtins.print")
    def test_report_generated_only_once(
        self,
        mock_print,
        mock_input,
        mock_domain,
        mock_https,
        mock_headers,
        mock_ssl,
        mock_report
    ):
        mock_domain.return_value = {"domain": "google.com"}
        mock_https.return_value = {"https_status": "Enabled"}
        mock_headers.return_value = {"coverage_percentage": 90}
        mock_ssl.return_value = {"certificate_status": "Valid"}

        webcheck.main()

        mock_report.assert_called_once()

    @patch("webcheck.check_https")
    @patch("builtins.input", side_effect=["1", "google.com", "6"])
    @patch("builtins.print")
    def test_application_returns_to_menu(
        self, mock_print, mock_input, mock_https
    ):
        webcheck.main()

        menu_calls = [
            call for call in mock_print.call_args_list
            if call.args and call.args[0] == "          WEBCHECK"
        ]

        self.assertEqual(len(menu_calls), 2)
        mock_https.assert_called_once_with("https://google.com")

if __name__ == "__main__":
    unittest.main()
