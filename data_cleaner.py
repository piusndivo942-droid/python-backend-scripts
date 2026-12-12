"""
Data & Dictionary Cleaner
Demonstrates safe dictionary lookups, type validation, and O(n) deduplication
for handling messy API payloads without raising KeyError or AttributeError.
"""

from typing import Any


def clean_active_users(raw_users: list[dict[str, Any]]) -> list[dict[str, str]]:
    """
    Filters active users, validates email strings, and removes duplicate emails
    while preserving order.
    Time Complexity: O(n) | Space Complexity: O(n)
    """
    seen_emails: set[str] = set()
    cleaned_users: list[dict[str, str]] = []

    for user in raw_users:
        if not isinstance(user, dict):
            continue

        if user.get("is_active") is not True:
            continue

        raw_email = user.get("email")
        if not isinstance(raw_email, str) or not raw_email.strip():
            continue

        normalized_email = raw_email.strip().lower()
        if normalized_email in seen_emails:
            continue

        seen_emails.add(normalized_email)
        name = user.get("name")
        clean_name = name.strip() if isinstance(name, str) and name.strip() else "Unknown"

        cleaned_users.append({"name": clean_name, "email": normalized_email})

    return cleaned_users


if __name__ == "__main__":
    sample_payload = [
        {"name": "Pius Ndivo", "email": " Pius@Example.com ", "is_active": True},
        {"name": "Duplicate User", "email": "pius@example.com", "is_active": True},
        {"name": "Inactive User", "email": "inactive@example.com", "is_active": False},
        {"name": "Missing Email", "is_active": True},
        {"name": "Bad Email Type", "email": 12345, "is_active": True},
        {"name": "Blank Email", "email": "   ", "is_active": True},
    ]

    result = clean_active_users(sample_payload)
    print("Cleaned Active Users:", result)
