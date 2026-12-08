
import json
from datetime import datetime, timezone


def generate_report(results, filename="webcheck_report.json"):

    report = {
        "tool": "WebCheck",
        "scan_date": datetime.now(timezone.utc).isoformat(),
        "results": results
    }

    with open(filename, "w", encoding="utf-8") as report_file:
        json.dump(report, report_file, indent=4)

    print("\nSecurity report saved successfully!")
    print("File:", filename)

    return report
