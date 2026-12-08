
from https_checker import check_https
from headers_checker import check_security_headers
from ssl_checker import check_ssl_certificate
from domain_checker import check_domain
from report_generator import generate_report
from url_validator import validate_website


def get_hostname(url):
    from urllib.parse import urlparse
    return urlparse(url).hostname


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

        is_valid, result = validate_website(website)

        if not is_valid:
            print("\nInvalid website:", result)
            continue

        url = result
        hostname = get_hostname(url)

        if choice == "1":
            check_https(url)

        elif choice == "2":
            check_security_headers(url)

        elif choice == "3":
            check_ssl_certificate(hostname)

        elif choice == "4":
            check_domain(hostname)

        elif choice == "5":

            print("\nStarting complete security scan...")

            results = {}

            results["domain"] = check_domain(hostname)
            results["https"] = check_https(url)
            results["security_headers"] = check_security_headers(url)

            if url.startswith("https://"):
                results["ssl"] = check_ssl_certificate(hostname)
            else:
                results["ssl"] = {
                    "hostname": hostname,
                    "ssl_connection": "Not Checked",
                    "error": "SSL check requires an HTTPS URL."
                }

            generate_report(results)


if __name__ == "__main__":
    main()
