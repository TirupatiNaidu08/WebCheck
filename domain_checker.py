
import socket

def check_domain(domain):
    print("\nDOMAIN INFORMATION")
    print("==============================")

    try:
        ip_address = socket.gethostbyname(domain)

        print("Domain Name:", domain)
        print("IP Address:", ip_address)
        print("DNS Resolution: Successful")

    except socket.gaierror:
        print("DNS Resolution: Failed")
        print("Could not find the domain.")


if __name__ == "__main__":
    website = input("Enter domain (example: google.com): ").strip()
    check_domain(website)
