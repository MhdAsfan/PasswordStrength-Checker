import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) < 8:
        feedback.append("Password too short (at least 8 characters recommended).")
    elif len(password) >= 12:
        score += 2
    else:
        score += 1

    # Uppercase letter check
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase letter check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special character check
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !@#).")

    # Strength rating
    if score < 3:
        strength = "Weak"
    elif score < 4:
        strength = "Medium"
    else:
        strength = "Strong" if score < 5 else "Very Strong"

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback
    }

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")
    
    result = check_password_strength(password)
    print(f"\nStrength: {result['strength']} (Score: {result['score']}/6)")
    
    if result['feedback']:
        print("\nSuggestions to improve:")
        for suggestion in result['feedback']:
            print(f"- {suggestion}")
    else:
        print("\nGreat! Your password is secure.")

if __name__ == "__main__":
    main()