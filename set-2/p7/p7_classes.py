# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026

class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print("Subject:", self.code, "-", self.title)


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
            return True
        else:
            print("Invalid grade", new_grade, "- it must be from 0 to 100. Grade not changed.")
            return False

    def update_info(self, new_name, new_grade):
        self.name = new_name
        self.set_grade(new_grade)

    def display_info(self):
        print("ID:", self.student_id, "| Name:", self.name, "| Grade:", self.__grade)


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print("Section:", self.name)
        self.subject.display_info()
        for student in self.students:
            student.display_info()
        print("Total students:", len(self.students))


def main():
    subject = Subject("ELEC4", "Python Programming")
    section = Section("IV-BSIT B", subject)

    student1 = Student("2021-001", "King Charles Volante", 88)
    student2 = Student("2021-002", "Ashley Tugade", 92)
    student3 = Student("2021-003", "Kelly Calimlim", 79)
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("--- Before the update ---")
    section.list_students()

    print()
    print("--- Updating student 2 and trying an invalid grade for student 3 ---")
    student2.update_info("Ashley Zhazney Tugade", 95)
    student3.set_grade(150)

    print()
    print("--- After the update ---")
    section.list_students()
    print("Student 1 grade read with get_grade():", student1.get_grade())


main()