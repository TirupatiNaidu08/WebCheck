
import re
from urllib.parse import urlparse


def validate_website(website):

    website = website.strip()

    if not website:
        return False, "Website address cannot be empty."

    if any(char.isspace() for char in website):
        return False, "Website address cannot contain spaces."

    if not website.startswith(("http://", "https://")):
        website = "https://" + website

    try:
        parsed_url = urlparse(website)

        if parsed_url.scheme not in ("http", "https"):
            return False, "Only HTTP and HTTPS URLs are supported."

        hostname = parsed_url.hostname

        if not hostname:
            return False, "Invalid website address."

        if len(hostname) > 253:
            return False, "Domain name is too long."

        if "." not in hostname:
            return False, "Please enter a complete domain name."

        labels = hostname.rstrip(".").split(".")

        for label in labels:
            if (
                not label
                or len(label) > 63
                or not re.fullmatch(
                    r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?",
                    label
                )
            ):
                return False, "Invalid domain name format."

        if len(labels[-1]) < 2:
            return False, "Invalid domain extension."

        return True, website

    except ValueError:
        return False, "Invalid website address."
