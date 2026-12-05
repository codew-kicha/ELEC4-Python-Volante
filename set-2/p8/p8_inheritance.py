# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 5, 2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello, I am " + self.name + " and I am " + str(self.age) + " years old.")


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print("Hi! I am " + self.name + ", " + str(self.age) + " years old, a " + self.course + " student.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print("Good day. I am Prof. " + self.name + " and I teach " + self.subject + ".")


def main():
    people = [
        Person("Arwin Volante", 30),
        Student("King Volante", 21, "BSIT"),
        Teacher("Charles Volante", 45, "Python Programming"),
    ]
    for person in people:
        person.introduce()


main()