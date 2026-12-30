import math
import string
from getpass import getpass

from pathlib import Path

def load_common_passwords():
    path = Path(__file__).parent / "common_passwords.txt"
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        # small fallback if the file is missing
        return {"password", "123456", "12345678", "qwerty", "letmein"}

COMMON_PASSWORDS = load_common_passwords()

def basic_checks(password):
    issues = []
    if len(password) < 12:
        issues.append("Use at least 12 characters.")
    if not any(c.islower() for c in password):
        issues.append("Add a lowercase letter.")
    if not any(c.isupper() for c in password):
        issues.append("Add an uppercase letter.")
    if not any(c.isdigit() for c in password):
        issues.append("Add a number.")
    if not any(c in string.punctuation for c in password):
        issues.append("Add a symbol.")
    return issues

def pattern_checks(password):
    issues = []
    lowered = password.lower()
    if lowered in COMMON_PASSWORDS:
        issues.append("This is a very common password.")
    else:
        # catch "password123!" style tricks: strip trailing digits and symbols
        base = lowered.rstrip(string.digits + string.punctuation)
        if base and base in COMMON_PASSWORDS:
            issues.append("This is a common password with extra characters added.")
    if any(password[i] == password[i+1] == password[i+2] for i in range(len(password) - 2)):
        issues.append("Avoid repeating the same character 3+ times.")
    return issues

def entropy_bits(password):
    pool = 0
    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(c in string.punctuation for c in password): pool += len(string.punctuation)
    return len(password) * math.log2(pool) if pool else 0

def rate(password):
    issues = basic_checks(password) + pattern_checks(password)
    bits = entropy_bits(password)
    if issues and bits < 50:
        label = "Weak"
    elif issues or bits < 70:
        label = "Fair"
    else:
        label = "Strong"
    return label, bits, issues

if __name__ == "__main__":
    pw = getpass("Enter a password to test: ")
    label, bits, issues = rate(pw)
    print(f"Rating: {label} (~{bits:.0f} bits, a rough estimate)")
    for issue in issues:
        print("-", issue)