
import requests

def check_https(url):
    print("\nChecking website:", url)
    print("--------------------------------")

    if not url.startswith("https://"):
        print("HTTPS Status: NOT ENABLED")

        return {
            "url": url,
            "https_status": "Not Enabled",
            "http_status_code": None
        }

    try:
        response = requests.get(url, timeout=10)

        print("HTTPS Status: ENABLED")
        print("Website Status Code:", response.status_code)
        print("Connection: Successful")

        return {
            "url": url,
            "https_status": "Enabled",
            "http_status_code": response.status_code
        }

    except requests.exceptions.SSLError:
        print("HTTPS Status: SSL CERTIFICATE ERROR")

        return {
            "url": url,
            "https_status": "SSL Certificate Error",
            "http_status_code": None
        }

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)

        return {
            "url": url,
            "https_status": "Connection Failed",
            "http_status_code": None,
            "error": str(error)
        }


if __name__ == "__main__":
    website = input("Enter website URL: ").strip()
    check_https(website)
