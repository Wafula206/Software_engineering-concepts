"""Password checker module."""
class PasswordChecker:
    # This is a simple password checker.
    def __init__(self, length: int = 8, special: bool = True, digits: bool = True, uppercase: bool = True, lowercase: bool = True):
        self.length = length
        self.special = special
        self.digits = digits
        self.uppercase = uppercase
        self.lowercase = lowercase

    def validate(self, password: str) -> bool:
        if len(password) < self.length:
            return False
        if self.special and not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
            return False
        if self.digits and not any(char.isdigit() for char in password):
            return False
        if self.uppercase and not any(char.isupper() for char in password):
            return False
        if self.lowercase and not any(char.islower() for char in password):
            return False
        return True

    def feedback(self, password: str) -> str:
        """Return detailed feedback on password."""
        issues = []

        if len(password) < self.length:
            issues.append(f"Length: Too short (at least {self.length} chars needed)")
        if self.uppercase and not any(char.isupper() for char in password):
            issues.append("Uppercase: Add at least one uppercase letter")
        if self.lowercase and not any(char.islower() for char in password):
            issues.append("Lowercase: Add at least one lowercase letter")
        if self.digits and not any(char.isdigit() for char in password):
            issues.append("Digits: Add at least one digit")
        if self.special and not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
            issues.append("Special chars: Add !@#$%^&* or similar")

        return "\n".join(issues) if issues else "Strong password!"

    def strength_score(self, password: str) -> int:
        """Rate password strength from 0-100."""
        score = 0
        score += min(len(password) * 3, 30)
        if any(char.isupper() for char in password):
            score += 15
        if any(char.islower() for char in password):
            score += 15
        if any(char.isdigit() for char in password):
            score += 20
        if any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
            score += 20
        return min(score, 100)


def main():
    checker = PasswordChecker()
    password = input("Enter password to check: ")
    is_valid = checker.validate(password)
    print(f"\nValid: {is_valid}")
    print(f"Strength: {checker.strength_score(password)}/100")
    print(f"Feedback:\n{checker.feedback(password)}")


if __name__ == "__main__":
    main()