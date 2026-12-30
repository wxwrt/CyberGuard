
import secrets
import string
import re

from history import add


def generate():
    print("\n=== PASSWORD GENERATOR ===")

    try:
        length = int(input("Password length (12-128): "))

        if not 12 <= length <= 128:
            print("Invalid length.")
            return

    except ValueError:
        print("Enter a number.")
        return

    characters = (
        string.ascii_letters
        + string.digits
        + "!@#$%^&*()-_=+"
    )

    password = "".join(
        secrets.choice(characters)
        for _ in range(length)
    )

    print("\nGenerated password:")
    print(password)

    add("PASSWORD_GENERATOR", f"Generated {length} characters")


def analyze():
    print("\n=== PASSWORD ANALYZER ===")

    password = input("Enter password: ")

    score = sum([
        len(password) >= 12,
        bool(re.search(r"[A-Z]", password)),
        bool(re.search(r"[a-z]", password)),
        bool(re.search(r"[0-9]", password)),
        bool(re.search(r"[^a-zA-Z0-9]", password))
    ])

    levels = [
        "Very weak",
        "Weak",
        "Moderate",
        "Good",
        "Strong",
        "Very strong"
    ]

    print(f"\nSecurity level: {levels[score]}")
    print(f"Score: {score}/5")

    add("PASSWORD_ANALYZER", f"Score {score}/5")
