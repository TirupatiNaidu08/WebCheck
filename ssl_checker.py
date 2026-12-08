
import ssl
import socket
from datetime import datetime, timezone


def check_ssl_certificate(hostname):

    print("\nChecking SSL Certificate:", hostname)
    print("--------------------------------")

    if not hostname or not isinstance(hostname, str):
        print("Error: Invalid hostname.")

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": "Hostname cannot be empty."
        }

    hostname = hostname.strip()

    if not hostname:
        print("Error: Hostname cannot be empty.")

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": "Hostname cannot be empty."
        }

    try:
        context = ssl.create_default_context()

        with socket.create_connection(
            (hostname, 443),
            timeout=10
        ) as connection:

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

                print(
                    "Certificate Issuer:",
                    issuer_name or "Not available"
                )

                expiry_value = certificate.get("notAfter")

                if not expiry_value:
                    raise ValueError(
                        "Certificate expiry date is unavailable."
                    )

                expiry_date = datetime.strptime(
                    expiry_value,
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

    except ssl.SSLCertVerificationError as error:
        print("SSL Certificate Verification Failed:", error)

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": "SSL Certificate Verification Failed"
        }

    except socket.timeout:
        print("SSL Check Failed: Connection timed out.")

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": "Connection Timeout"
        }

    except socket.gaierror:
        print("DNS Resolution Failed.")

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": "DNS Resolution Failed"
        }

    except (ssl.SSLError, OSError, ValueError) as error:
        print("SSL Check Failed:", error)

        return {
            "hostname": hostname,
            "ssl_connection": "Failed",
            "error": str(error)
        }


if __name__ == "__main__":
    website = input(
        "Enter website domain (example: google.com): "
    ).strip()

    check_ssl_certificate(website)
