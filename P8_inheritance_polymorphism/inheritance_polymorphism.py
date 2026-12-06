class Person:
    """Parent class. Every person has a name and an age."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_role(self):
        return "Person"

    def work(self):
        return "is doing something"

    def get_details(self):
        return f"{self.get_role()}: {self.name}, {self.age} years old"


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def get_role(self):
        return "Student"

    def work(self):
        return f"is studying {self.course}"

    def get_details(self):
        return super().get_details() + f", ID {self.student_id}, {self.course}"


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def get_role(self):
        return "Teacher"

    def work(self):
        return f"is teaching {self.subject}"

    def get_details(self):
        return super().get_details() + f", teaches {self.subject}"


class Staff(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def get_role(self):
        return "Staff"

    def work(self):
        return f"is working in the {self.department} office"

    def get_details(self):
        return super().get_details() + f", {self.department} department"


def main():
    people = [
        Person("Alex Reyes", 40),
        Student("Mark Allen Medrano", 21, "2022-0001", "BSIT"),
        Teacher("Maria Santos", 35, "Python Programming"),
        Staff("Jose Cruz", 45, "Registrar"),
    ]

    print("=== Polymorphism Demo ===")
    for person in people:
        print(person.get_details())
        print(f"  -> {person.name} {person.work()}.")

    print("\n=== Checking the class of each object ===")
    for person in people:
        print(f"{person.name}: is a Person? {isinstance(person, Person)} | is a Student? {isinstance(person, Student)}")


main()
