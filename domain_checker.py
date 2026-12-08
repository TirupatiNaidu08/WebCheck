
import socket


def check_domain(domain):
    print("\nDOMAIN INFORMATION")
    print("==============================")

    domain = domain.strip()

    if not domain:
        print("Error: Domain cannot be empty.")

        return {
            "domain": domain,
            "ip_address": None,
            "dns_resolution": "Failed",
            "error": "Domain cannot be empty."
        }

    try:
        ip_address = socket.gethostbyname(domain)

        print("Domain Name:", domain)
        print("IP Address:", ip_address)
        print("DNS Resolution: Successful")

        return {
            "domain": domain,
            "ip_address": ip_address,
            "dns_resolution": "Successful"
        }

    except socket.gaierror:
        print("DNS Resolution: Failed")
        print("Could not resolve the domain.")

        return {
            "domain": domain,
            "ip_address": None,
            "dns_resolution": "Failed",
            "error": "DNS resolution failed."
        }

    except OSError as error:
        print("DNS Check Error:", error)

        return {
            "domain": domain,
            "ip_address": None,
            "dns_resolution": "Failed",
            "error": str(error)
        }


if __name__ == "__main__":
    website = input("Enter domain (example: google.com): ")
    check_domain(website)
