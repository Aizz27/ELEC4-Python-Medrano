import os

# The data file is saved in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")


def add_student():
    name = input("Student name: ").strip().title()
    section = input("Section (e.g. IV-BSIT B): ").strip().upper()
    grade = input("Grade: ").strip()

    if name == "" or not grade.replace(".", "", 1).isdigit():
        print("Invalid input. Name is required and grade must be a number.")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{section},{grade}\n")
    print(f"{name} was saved to the file.")


def read_students():
    """Read the file and return a list of (name, section, grade)."""
    try:
        with open(FILE_NAME, "r") as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        return []

    students = []
    for line in lines:
        if line.strip() == "":
            continue
        name, section, grade = line.split(",")
        students.append((name, section, float(grade)))
    return students


def view_students():
    students = read_students()
    if len(students) == 0:
        print("No records yet.")
        return

    print("\nNo.  Name                 Section      Grade")
    for number, (name, section, grade) in enumerate(students, start=1):
        print(f"{number:<4} {name:<20} {section:<12} {grade}")
    print("Total records:", len(students))

def search_student():
    keyword = input("Enter name to search: ").strip().title()
    found = False
    for name, section, grade in read_students():
        if keyword in name:
            print(f"Found: {name} | {section} | {grade}")
            found = True
    if not found:
        print("No student found.")


def delete_student():
    name_to_delete = input("Enter the exact name to delete: ").strip().title()
    students = read_students()
    remaining = [s for s in students if s[0] != name_to_delete]

    if len(remaining) == len(students):
        print("Student not found.")
        return

    with open(FILE_NAME, "w") as file:
        for name, section, grade in remaining:
            file.write(f"{name},{section},{grade}\n")
    print(f"{name_to_delete} was deleted.")


def main():
    while True:
        print("\n=== Student Information File System ===")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Delete student")
        print("5. Exit")
        choice = input("Choose (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 to 5.")

main()