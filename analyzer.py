import string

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

if __name__ == "__main__":
    pw = input("Enter a password to test: ")
    problems = basic_checks(pw)
    print("Looks good!" if not problems else "\n".join(problems))