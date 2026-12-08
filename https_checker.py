
import requests


def check_https(url):
    print("\nChecking website:", url)
    print("--------------------------------")

    if not url or not isinstance(url, str):
        print("Error: Invalid website URL.")

        return {
            "url": url,
            "https_status": "Invalid URL",
            "http_status_code": None,
            "error": "Website URL cannot be empty."
        }

    url = url.strip()

    if not url.startswith( "https://"):
        print("HTTPS Status: NOT ENABLED")

        return {
            "url": url,
            "https_status": "Not Enabled",
            "http_status_code": None,
            "error": "URL does not use HTTPS."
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

    except requests.exceptions.Timeout:
        print("Connection Error: Request timed out.")

        return {
            "url": url,
            "https_status": "Connection Timeout",
            "http_status_code": None,
            "error": "The website took too long to respond."
        }

    except requests.exceptions.SSLError:
        print("HTTPS Status: SSL CERTIFICATE ERROR")

        return {
            "url": url,
            "https_status": "SSL Certificate Error",
            "http_status_code": None,
            "error": "SSL certificate verification failed."
        }

    except requests.exceptions.ConnectionError:
        print("Connection Error: Could not connect to website.")

        return {
            "url": url,
            "https_status": "Connection Failed",
            "http_status_code": None,
            "error": "Could not establish a connection."
        }

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

        return {
            "url": url,
            "https_status": "Request Failed",
            "http_status_code": None,
            "error": str(error)
        }


if __name__ == "__main__":
    website = input("Enter website URL: ").strip()
    check_https(website)
