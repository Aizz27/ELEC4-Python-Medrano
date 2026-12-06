class Student:
    def __init__(self, student_id, name, section):
        self.student_id = student_id
        self.name = name
        self.section = section
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def get_average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def get_status(self):
        if len(self.grades) == 0:
            return "No grades yet"
        if self.get_average() >= 60:
            return "Passed"
        return "Failed"

    def __str__(self):
        return (f"ID: {self.student_id} | {self.name} | {self.section} | "
                f"Average: {self.get_average():.2f} | {self.get_status()}")


class StudentManager:
    def __init__(self):
        self.students = {}   # key = student id, value = Student object

    def add_student(self, student_id, name, section):
        if student_id in self.students:
            print("That ID already exists.")
            return
        self.students[student_id] = Student(student_id, name, section)
        print(f"{name} was added.")

    def remove_student(self, student_id):
        if student_id in self.students:
            removed = self.students.pop(student_id)
            print(f"{removed.name} was removed.")
        else:
            print("Student not found.")

    def find_student(self, student_id):
        return self.students.get(student_id)

    def add_grade(self, student_id, grade):
        student = self.find_student(student_id)
        if student is None:
            print("Student not found.")
            return
        student.add_grade(grade)
        print(f"Grade {grade} added to {student.name}.")

    def show_all(self):
        if len(self.students) == 0:
            print("No students yet.")
            return
        print()
        for student in self.students.values():
            print(student)


def ask_grade():
    while True:
        value = input("Grade (0-100): ")
        if value.replace(".", "", 1).isdigit() and 0 <= float(value) <= 100:
            return float(value)
        print("Invalid grade. Please type a number from 0 to 100.")


def main():
    manager = StudentManager()

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student")
        print("2. Add grade to a student")
        print("3. Show all students")
        print("4. Show one student")
        print("5. Remove student")
        print("6. Exit")
        choice = input("Choose (1-6): ")

        if choice == "1":
            student_id = input("Student ID: ").strip()
            name = input("Name: ").strip().title()
            section = input("Section: ").strip().upper()
            manager.add_student(student_id, name, section)
        elif choice == "2":
            student_id = input("Student ID: ").strip()
            if manager.find_student(student_id) is None:
                print("Student not found.")
            else:
                manager.add_grade(student_id, ask_grade())
        elif choice == "3":
            manager.show_all()
        elif choice == "4":
            student = manager.find_student(input("Student ID: ").strip())
            print(student if student else "Student not found.")
        elif choice == "5":
            manager.remove_student(input("Student ID: ").strip())
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 to 6.")


main()

