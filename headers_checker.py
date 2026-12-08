
import requests


def check_security_headers(url):
    print("\nWebsite:", url)
    print("================================")

    security_headers = {
        "Content-Security-Policy": "Helps control which resources can load.",
        "Strict-Transport-Security": "Encourages browsers to use HTTPS.",
        "X-Content-Type-Options": "Helps prevent MIME-type sniffing.",
        "Referrer-Policy": "Controls referrer information.",
        "Permissions-Policy": "Controls access to browser features.",
        "X-Frame-Options": "Helps protect against clickjacking."
    }

    try:
        response = requests.get(url, timeout=15)

        print("HTTP Status:", response.status_code)
        print("\nSECURITY HEADER RESULTS")
        print("--------------------------------")

        found = 0
        missing = 0
        header_results = {}

        for header, description in security_headers.items():
            value = response.headers.get(header)

            if value:
                print("\n[FOUND]", header)
                print("Value:", value)
                found += 1
                status = "Found"
            else:
                print("\n[MISSING]", header)
                missing += 1
                status = "Missing"

            print("Purpose:", description)

            header_results[header] = {
                "status": status,
                "value": value,
                "purpose": description
            }

        total = len(security_headers)
        score = round((found / total) * 100)

        print("\n================================")
        print("WEBCHECK SECURITY SUMMARY")
        print("================================")
        print("Total headers checked:", total)
        print("Headers found:", found)
        print("Headers missing:", missing)
        print("Security header coverage:", str(score) + "%")
        print("Note: This is a header coverage score, not a complete security rating.")

        return {
            "website": url,
            "http_status": response.status_code,
            "total_headers": total,
            "headers_found": found,
            "headers_missing": missing,
            "coverage_percentage": score,
            "header_details": header_results
        }

    except requests.exceptions.Timeout:
        print("Connection Error: Request timed out.")

        return {
            "website": url,
            "error": "Connection Timeout"
        }

    except requests.exceptions.SSLError:
        print("SSL Certificate Error")

        return {
            "website": url,
            "error": "SSL Certificate Error"
        }

    except requests.exceptions.ConnectionError:
        print("Connection Error: Could not connect to website.")

        return {
            "website": url,
            "error": "Connection Failed"
        }

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

        return {
            "website": url,
            "error": str(error)
        }


if __name__ == "__main__":
    website = input("Enter HTTPS website URL: ").strip()

    if website.startswith("https://"):
        check_security_headers(website)
    else:
        print("Please enter a URL starting with https://")
