import re

def check_password_strength(password):
    # Minimum length
    if len(password) < 8:
        return False

    # Uppercase letter
    if not re.search(r"[A-Z]", password):
        return False

    # Lowercase letter
    if not re.search(r"[a-z]", password):
        return False

    # Digit
    if not re.search(r"[0-9]", password):
        return False

    # Special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False

    return True


while True:
    pwd = input("Enter a password: ")

    if check_password_strength(pwd):
        print("✅ Strong password!")
        break
    else:
        print("❌ Incorrect password — does not meet all criteria.\n")
