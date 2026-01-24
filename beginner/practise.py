class School():
    def __init__(self, name, location, num_students):
        self.name = name
        self.location = location
        self.num_students = num_students

    def describe(self):
        return f"School Name: {self.name}, Location: {self.location}, Number of Students: {self.num_students}"
    
    """School details"""
def prompt_school():
    name = input("Enter school name: ").strip()
    location = input("Enter school location: ").strip()
    while True:
        num_students_input = input("Enter number of students: ").strip()
        if num_students_input.isdigit():
            num_students = int(num_students_input)
            break
        else:
            print("Please enter a valid number for students.")
    return School(name, location, num_students)
"""main function to run the program"""
def main():
    school = prompt_school()
    print(school.describe())

if __name__ == "__main__":
    main()
    
    
        
    

        