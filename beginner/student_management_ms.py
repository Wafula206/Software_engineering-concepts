"""Beginner-friendly Student Management System (CLI).

What you can do:
- List students
- Add a student
- Update a student's age or grade
- Delete a student
- Search by name
"""

# Each student is stored as a small dictionary.

students = [
    {"name": "Brian", "age": 20, "grade": 88},
    {"name": "Alice", "age": 22, "grade": 92},
    {"name": "John", "age": 19, "grade": 79},
    {"name": "Josca", "age": 21, "grade": 85},
    {"name": "Divinah", "age": 20, "grade": 90},
    {"name": "Celee", "age": 23, "grade": 95},
    {"name": "Ishal", "age": 22, "grade": 87},
    {"name": "Esther", "age": 21, "grade": 91},
]


def list_students():
    if not students:
        print("No students yet.\n")
        return

    print("Students:")
    for i, s in enumerate(students, start=1):
        print(f"{i}. {s['name']} | Age: {s['age']} | Grade: {s['grade']}")
    print()


def get_student_index(name):
    name = name.strip().title()
    for i, s in enumerate(students):
        if s["name"] == name:
            return i
    return None


def add_student():
    name = input("Name: ").strip().title()
    if not name:
        print("Name cannot be empty.\n")
        return
    if get_student_index(name) is not None:
        print("That student already exists.\n")
        return

    try:
        age = int(input("Age: "))
        grade = int(input("Grade (0-100): "))
    except ValueError:
        print("Age and grade must be numbers.\n")
        return

    students.append({"name": name, "age": age, "grade": grade})
    print("Student added!\n")


def update_student():
    name = input("Which student to update? ").strip().title()
    idx = get_student_index(name)
    if idx is None:
        print("Student not found.\n")
        return

    student = students[idx]
    print("Leave blank to keep the current value.")
    new_age = input(f"New age (current {student['age']}): ").strip()
    new_grade = input(f"New grade (current {student['grade']}): ").strip()

    if new_age:
        try:
            student["age"] = int(new_age)
        except ValueError:
            print("Invalid age ignored.")

    if new_grade:
        try:
            student["grade"] = int(new_grade)
        except ValueError:
            print("Invalid grade ignored.")

    print("Student updated!\n")


def delete_student():
    name = input("Which student to delete? ").strip().title()
    idx = get_student_index(name)
    if idx is None:
        print("Student not found.\n")
        return
    students.pop(idx)
    print("Student removed.\n")


def search_students():
    term = input("Search name: ").strip().title()
    results = [s for s in students if term in s["name"]]
    if not results:
        print("No matches.\n")
        return
    for s in results:
        print(f"- {s['name']} (Age: {s['age']}, Grade: {s['grade']})")
    print()


def show_menu():
    print("STUDENT MANAGEMENT SYSTEM")
    print("1. List students")
    print("2. Add student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Search students")
    print("6. Exit")


def main():
    print("Welcome!\n")
    while True:
        show_menu()
        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            list_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            search_students()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
    avg = sum(student["grade"] for student in students) / len(students)
