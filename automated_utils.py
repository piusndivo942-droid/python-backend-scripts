"""
Automation Utilities
Command-line helper functions for password strength auditing and
summarizing structured CSV transaction data using Python's standard library.
"""

import csv
import io
import string


def check_password_strength(password: str) -> dict[str, object]:
    """
    Evaluates a password against standard security criteria.
    Time Complexity: O(n) where n is the length of the password.
    """
    if not isinstance(password, str):
        return {"valid": False, "score": 0, "issues": ["Password must be a string."]}

    issues = []
    if len(password) < 8:
        issues.append("Must be at least 8 characters long.")
    if not any(ch.isupper() for ch in password):
        issues.append("Must include at least one uppercase letter.")
    if not any(ch.islower() for ch in password):
        issues.append("Must include at least one lowercase letter.")
    if not any(ch.isdigit() for ch in password):
        issues.append("Must include at least one digit.")
    if not any(ch in string.punctuation for ch in password):
        issues.append("Must include at least one special character.")

    score = 5 - len(issues)
    return {"valid": len(issues) == 0, "score": f"{score}/5", "issues": issues}


def summarize_csv_expenses(csv_text: str) -> dict[str, float]:
    """
    Parses CSV expense rows and aggregates total spending per category.
    Safely skips malformed or negative amount rows.
    """
    totals: dict[str, float] = {}
    reader = csv.DictReader(io.StringIO(csv_text.strip()))

    for row in reader:
        category = (row.get("category") or "Uncategorized").strip()
        raw_amount = row.get("amount")

        try:
            amount = float(raw_amount) if raw_amount is not None else 0.0
            if amount < 0:
                continue
            totals[category] = round(totals.get(category, 0.0) + amount, 2)
        except ValueError:
            continue

    return totals


if __name__ == "__main__":
    print("Password Check:", check_password_strength("EmbuDev2026!"))

    sample_csv = """
    date,category,amount
    2026-12-01,Internet,1500.00
    2026-12-02,Transport,350.50
    2026-12-03,Internet,1000.00
    2026-12-04,Food,invalid_number
    """
    print("Expense Totals:", summarize_csv_expenses(sample_csv))
