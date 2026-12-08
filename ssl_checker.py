import ssl
import socket
from datetime import datetime, timezone


def check_ssl_certificate(hostname):

    print("\nChecking SSL Certificate:", hostname)
    print("--------------------------------")

    try:
        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=10) as connection:
            with context.wrap_socket(
                connection,
                server_hostname=hostname
            ) as secure_socket:

                certificate = secure_socket.getpeercert()

                print("SSL Connection: Successful")

                issuer = certificate.get("issuer", ())

                issuer_name = ", ".join(
                    value
                    for group in issuer
                    for key, value in group
                    if key == "organizationName"
                )

                print("Certificate Issuer:", issuer_name or "Not available")

                expiry_date = datetime.strptime(
                    certificate["notAfter"],
                    "%b %d %H:%M:%S %Y %Z"
                ).replace(tzinfo=timezone.utc)

                current_date = datetime.now(timezone.utc)
                remaining = (expiry_date - current_date).days

                print("Certificate Expiry:", expiry_date)
                print("Days Remaining:", remaining)

                if remaining > 0:
                    status = "Valid"
                else:
                    status = "Expired"

                print(f"Certificate Status: {status}")

                return {
                    "hostname": hostname,
                    "ssl_connection": "Successful",
                    "certificate_issuer": issuer_name or "Not available",
                    "certificate_expiry": expiry_date.isoformat(),
                    "days_remaining": remaining,
                    "certificate_status": status
                }

    except Exception as error:
        print("SSL Check Failed:", error)

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": str(error)
        }


if __name__ == "__main__":
    website = input("Enter website domain (example: google.com): ").strip()
    check_ssl_certificate(website)