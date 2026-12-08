
import requests


def check_https(url):

    print("\nChecking website:", url)
    print("--------------------------------")

    # Check whether the URL starts with HTTPS
    if not url.startswith("https://"):
        print("HTTPS Status: NOT ENABLED")
        return

    try:
        # Connect to the website
        response = requests.get(
            url,
            timeout=10
        )

        print("HTTPS Status: ENABLED")
        print("Website Status Code:", response.status_code)
        print("Connection: Successful")

    except requests.exceptions.SSLError:
        print("HTTPS Status: SSL CERTIFICATE ERROR")

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)


# Ask the user for a website
website = input("Enter website URL: ")

check_https(website)
