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

add_student()
view_students()
