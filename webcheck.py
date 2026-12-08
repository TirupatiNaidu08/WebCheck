
from https_checker import check_https
from headers_checker import check_security_headers
from ssl_checker import check_ssl_certificate
from domain_checker import check_domain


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
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ").strip()

        if choice == "5":
            print("Thank you for using WebCheck!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid option. Please select 1-5.")
            continue

        website = input("Enter website domain or URL: ").strip()

        if choice == "1":
            check_https(website)

        elif choice == "2":
            if not website.startswith("https://"):
                website = "https://" + website
            check_security_headers(website)

        elif choice == "3":
            website = website.replace("https://", "").replace("http://", "").split("/")[0]
            check_ssl_certificate(website)

        elif choice == "4":
            website = website.replace("https://", "").replace("http://", "").split("/")[0]
            check_domain(website)


if __name__ == "__main__":
    main()
