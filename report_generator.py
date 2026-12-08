
import json
from datetime import datetime, timezone


def generate_report(results, filename="webcheck_report.json"):

    if not isinstance(results, dict):
        raise TypeError("Results must be provided as a dictionary.")

    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("Report filename cannot be empty.")

    report = {
        "tool": "WebCheck",
        "version": "1.0.0",
        "scan_date": datetime.now(timezone.utc).isoformat(),
        "report_status": "Completed",
        "results": results
    }

    try:
        with open(filename, "w", encoding="utf-8") as report_file:
            json.dump(report, report_file, indent=4, ensure_ascii=False)

        print("\nSecurity report saved successfully!")
        print("File:", filename)

        return report

    except OSError as error:
        print("\nReport Generation Failed:", error)

        raise


if __name__ == "__main__":
    sample_results = {
        "domain": {
            "domain": "example.com",
            "dns_resolution": "Successful"
        },
        "https": {
            "https_status": "Enabled"
        }
    }

    generate_report(sample_results)
