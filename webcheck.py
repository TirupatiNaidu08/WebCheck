
from https_checker import check_https
from headers_checker import check_security_headers
from ssl_checker import check_ssl_certificate
from domain_checker import check_domain
from report_generator import generate_report


def main():

    while True:
        print("\n================================")
        print("          WEBCHECK")
        print("     Website Security Tool")
        print("================================")

        print("1. HTTPS Checker")
        print("2. Security Headers Checker")
        print("3. SSL Certificate Checker")
        print("4. Domain Information Checker")
        print("5. Generate Security Report")
        print("6. Exit")

        choice = input("\nSelect an option (1-6): ").strip()

        if choice == "6":
            print("Thank you for using WebCheck!")
            break

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid option. Please select 1-6.")
            continue

        website = input("Enter website domain or URL: ").strip()

        if not website:
            print("Please enter a website.")
            continue

        if choice == "1":
            check_https(website)

        elif choice == "2":
            if not website.startswith("https://"):
                website = "https://" + website

            check_security_headers(website)

        elif choice == "3":
            hostname = website.replace(
                "https://", ""
            ).replace(
                "http://", ""
            ).split("/")[0]

            check_ssl_certificate(hostname)

        elif choice == "4":
            hostname = website.replace(
                "https://", ""
            ).replace(
                "http://", ""
            ).split("/")[0]

            check_domain(hostname)

        elif choice == "5":

            hostname = website.replace(
                "https://", ""
            ).replace(
                "http://", ""
            ).split("/")[0]

            print("\nStarting complete security scan...")

            results = {}

            results["domain"] = check_domain(hostname)

            url = website
            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            results["https"] = check_https(url)

            if url.startswith("https://"):
                results["security_headers"] = check_security_headers(url)
            else:
                results["security_headers"] = {
                    "website": url,
                    "error": "HTTPS is not enabled"
                }

            results["ssl"] = check_ssl_certificate(hostname)

            generate_report(results)


if __name__ == "__main__":
    main()
