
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

        for header, description in security_headers.items():
            value = response.headers.get(header)

            if value:
                print("\n[FOUND]", header)
                print("Value:", value)
                found += 1
            else:
                print("\n[MISSING]", header)
                missing += 1

            print("Purpose:", description)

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

    except requests.exceptions.SSLError:
        print("SSL Certificate Error")

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)


if __name__ == "__main__":
    website = input("Enter HTTPS website URL: ").strip()

    if website.startswith("https://"):
        check_security_headers(website)
    else:
        print("Please enter a URL starting with https://")
