import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # 1. Check Length
    if len(password) < 8:
        feedback.append("Password should be at least 8 characters long.")
    elif len(password) >= 12:
        strength += 2
    else:
        strength += 1

    # 2. Check for Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # 3. Check for Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # 4. Check for Numbers
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add at least one number.")

    # 5. Check for Special Characters
    if re.search(r"[!@#$%^&*(),.?:{}|<>]", password):
        strength += 1
    else:
        feedback.append("Add at least one special character (e.g., !@#$).")

    # Determine final strength
    if strength < 3:
        result = "Weak"
    elif strength < 5:
        result = "Medium"
    else:
        result = "Strong"

    return result, feedback

# --- Main part of the script ---
print("--- Password Strength Checker ---")
print("A strong password has 12+ chars, upper, lower, numbers, and symbols.")

try:
    while True:
        user_password = input("\nEnter your password (or type 'exit' to quit): ")
        if user_password.lower() == 'exit':
            break

        strength, feedback = check_password_strength(user_password)

        print(f"\nPassword Strength: {strength}")
        if feedback:
            print("Suggestions to improve:")
            for suggestion in feedback:
                print(f"- {suggestion}")
        else:
            print("Great password!")

except KeyboardInterrupt:
    print("\nExiting...")
