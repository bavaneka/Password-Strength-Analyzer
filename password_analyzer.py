import re
import hashlib

# Common weak passwords
common_passwords = [
    "password", "123456", "123456789", "qwerty",
    "abc123", "password123", "admin", "welcome"
]

# Store old password hashes
old_password_hashes = []

def analyze_password(password):
    score = 0
    suggestions = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Increase password length to at least 8-12 characters.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Uniqueness Check
    if password.lower() in common_passwords:
        suggestions.append("Avoid common passwords.")
        score -= 1

    # Strength Rating
    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


password = input("Enter your password: ")

strength, suggestions = analyze_password(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)

hashed_password = hash_password(password)

print("\nSHA-256 Hashed Password:")
print(hashed_password)

# Check Password Reuse
if hashed_password in old_password_hashes:
    print("\nWarning: Password has been used before!")
else:
    print("\nPassword is unique.")
    old_password_hashes.append(hashed_password)