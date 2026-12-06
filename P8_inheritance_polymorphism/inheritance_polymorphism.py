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


print(Student("Mark", 21, "001", "BSIT").get_details())