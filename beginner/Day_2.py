def validate_score(score: float) -> float:
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be a number.")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")
    return float(score)


class GradeCalculator:
    """Calculate and describe a letter grade for a numeric score."""

    def __init__(self, score: float):
        self.score = validate_score(score)

    def letter_grade(self) -> str:
        if self.score >= 90:
            return "A"
        if self.score >= 80:
            return "B"
        if self.score >= 70:
            return "C"
        if self.score >= 60:
            return "D"
        return "F"

    def describe(self) -> str:
        descriptions = {
            "A": "Excellent work!",
            "B": "Good job. Keep pushing!",
            "C": "Fair effort. Review the tough spots.",
            "D": "Below average. More practice will help.",
            "F": "Failing. Focus on the fundamentals and try again.",
        }
        grade = self.letter_grade()
        return descriptions.get(grade, "No description available.")


def prompt_for_score() -> float:
    """Prompt the user until a valid numeric score is provided."""
    while True:
        raw = input("Enter a score between 0 and 100: ").strip()
        try:
            return validate_score(float(raw))
        except (TypeError, ValueError):
            print("Please enter a number from 0 to 100.")


def main() -> None:
    score = prompt_for_score()
    calculator = GradeCalculator(score)
    grade = calculator.letter_grade()
    print(f"Score: {calculator.score:.1f} -> Grade: {grade}")
    print(calculator.describe())


if __name__ == "__main__":
    main()

