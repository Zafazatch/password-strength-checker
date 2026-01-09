import re

def check_password_strength(password):
    """Check the strength of a password."""
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase check
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    # Special character check
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Add at least one special character (!@#$% etc.).")

    # Strength rating
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "strength": strength,
        "score": score,
        "feedback": feedback
    }

def main():
    print("🔐 Password Strength Checker")
    print("=" * 30)
    
    password = input("Enter a password to check: ")
    result = check_password_strength(password)
    
    print(f"\nStrength: {result['strength']}")
    print(f"Score: {result['score']}/5")
    
    if result['feedback']:
        print("\nSuggestions to improve:")
        for suggestion in result['feedback']:
            print(f" - {suggestion}")

if __name__ == "__main__":
    main()