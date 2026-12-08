
import unittest
import json
import os
import tempfile
from unittest.mock import patch

from report_generator import generate_report


class TestReportGenerator(unittest.TestCase):

    def test_report_creation(self):
        sample_results = {
            "domain": {
                "domain": "example.com",
                "ip_address": "93.184.216.34",
                "dns_resolution": "Successful"
            }
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "test_report.json")

            report = generate_report(sample_results, filename)

            self.assertTrue(os.path.exists(filename))

            with open(filename, "r", encoding="utf-8") as file:
                saved_report = json.load(file)

            self.assertEqual(saved_report["tool"], "WebCheck")
            self.assertEqual(saved_report["version"], "1.0.0")
            self.assertEqual(saved_report["report_status"], "Completed")
            self.assertEqual(saved_report["results"], sample_results)
            self.assertIn("scan_date", saved_report)

            self.assertEqual(report["results"], sample_results)

    def test_invalid_results_input(self):
        with self.assertRaises(TypeError):
            generate_report("invalid results", "test.json")

    def test_empty_filename(self):
        with self.assertRaises(ValueError):
            generate_report({"domain": {}}, "   ")

    def test_file_writing_failure(self):
        with patch("builtins.open", side_effect=OSError("Permission denied")):
            with self.assertRaises(OSError):
                generate_report({"domain": {}}, "test_report.json")

    def test_unicode_report_content(self):
        sample_results = {
            "message": "Security check completed ✓"
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "unicode_report.json")

            generate_report(sample_results, filename)

            with open(filename, "r", encoding="utf-8") as file:
                saved_report = json.load(file)

            self.assertEqual(
                saved_report["results"]["message"],
                "Security check completed ✓"
            )


if __name__ == "__main__":
    unittest.main()
