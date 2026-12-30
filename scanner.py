
from urllib.parse import urlparse
from history import add


def scan():
    print("\n=== URL SECURITY SCANNER ===")

    address = input("Enter URL: ").strip()

    if not address:
        print("URL cannot be empty.")
        return

    if "://" not in address:
        address = "https://" + address

    parsed = urlparse(address)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        print("Invalid URL.")
        return

    domain = parsed.hostname
    warnings = []

    if parsed.scheme != "https":
        warnings.append("No HTTPS")

    if "@" in parsed.netloc:
        warnings.append("Suspicious @ symbol")

    if domain.startswith("xn--") or ".xn--" in domain:
        warnings.append("Punycode domain")

    if len(domain) > 50:
        warnings.append("Unusually long domain")

    suspicious_words = [
        "login",
        "verify",
        "free-gift",
        "password",
        "wallet"
    ]

    if any(word in address.lower() for word in suspicious_words):
        warnings.append("Suspicious keywords")

    print("\nDomain:", domain)

    if warnings:
        print("\n[!] WARNING")

        for warning in warnings:
            print(" -", warning)
    else:
        print("\n[+] No basic suspicious indicators.")

    print("\nThis is a heuristic scan, not a reputation check.")

    add("URL_SCANNER", f"{domain}: {len(warnings)} indicators")

