
import unittest
import json
import os
import tempfile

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

            filename = os.path.join(
                temp_dir,
                "test_report.json"
            )

            with open(os.devnull, "w") as devnull:
                report = generate_report(
                    sample_results,
                    filename
                )

            self.assertTrue(os.path.exists(filename))

            with open(filename, "r", encoding="utf-8") as file:
                saved_report = json.load(file)

            self.assertEqual(saved_report["tool"], "WebCheck")
            self.assertEqual(saved_report["results"], sample_results)
            self.assertIn("scan_date", saved_report)

            self.assertEqual(report["results"], sample_results)


if __name__ == "__main__":
    unittest.main()
