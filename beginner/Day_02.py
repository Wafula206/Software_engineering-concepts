class Student:
    """Represents a student and can describe their details."""

    def __init__(self, name: str, course: str, department: str):
        self.name = name
        self.course = course
        self.department = department

    def describe(self) -> str:
        return f"Name: {self.name}, Course: {self.course}, Department: {self.department}"


def prompt_student() -> Student:
    """Collect student details from user input."""
    name = input("Enter your name: ").strip()
    course = input("Enter your course: ").strip()
    department = input("Enter your department: ").strip()
    return Student(name, course, department)


def main() -> None:
    student = prompt_student()
    print(student.describe())


if __name__ == "__main__":
    main()