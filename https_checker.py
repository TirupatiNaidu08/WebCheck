
import requests

def check_https(url):
    print("\nChecking website:", url)
    print("--------------------------------")

    if not url.startswith("https://"):
        print("HTTPS Status: NOT ENABLED")
        return

    try:
        response = requests.get(url, timeout=10)
        print("HTTPS Status: ENABLED")
        print("Website Status Code:", response.status_code)
        print("Connection: Successful")

    except requests.exceptions.SSLError:
        print("HTTPS Status: SSL CERTIFICATE ERROR")

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)


if __name__ == "__main__":
    website = input("Enter website URL: ").strip()
    check_https(website)
