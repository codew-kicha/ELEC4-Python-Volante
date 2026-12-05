# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 5, 2026

FILE_NAME = "students.txt"


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    students.append(parts)
    except FileNotFoundError:
        print("No students.txt yet. Starting with an empty list.")
    return students


def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write("|".join(student) + "\n")


def find_student(students, student_id):
    for student in students:
        if student[0] == student_id:
            return student
    return None


def get_average():
    while True:
        text = input("Enter general average: ")
        try:
            average = float(text)
            return str(average)
        except ValueError:
            print("Invalid! The average must be a number, not letters.")


def add_student(students):
    student_id = input("Enter student ID: ").strip()
    if student_id == "":
        print("ID cannot be empty.")
        return
    if find_student(students, student_id) != None:
        print("That ID already exists.")
        return
    name = input("Enter full name: ").strip()
    section = input("Enter course/section: ").strip()
    average = get_average()

    record = [student_id, name, section, average]
    students.append(record)
    with open(FILE_NAME, "a") as file:
        file.write("|".join(record) + "\n")
    print("Student saved to", FILE_NAME)


def display_students(students):
    if len(students) == 0:
        print("There are no records yet.")
    else:
        print("ID | Full Name | Course/Section | Average")
        for student in students:
            print(student[0], "|", student[1], "|", student[2], "|", student[3])
        print("Total records:", len(students))


def search_student(students):
    student_id = input("Enter the student ID to search: ").strip()
    student = find_student(students, student_id)
    if student == None:
        print("No student has that ID.")
    else:
        print("ID:", student[0])
        print("Full Name:", student[1])
        print("Course/Section:", student[2])
        print("Average:", student[3])


def update_student(students):
    student_id = input("Enter the student ID to update: ").strip()
    student = find_student(students, student_id)
    if student == None:
        print("No student has that ID.")
        return
    print("Press Enter to keep the old value.")
    new_name = input("Enter new full name (" + student[1] + "): ").strip()
    new_section = input("Enter new course/section (" + student[2] + "): ").strip()
    if new_name != "":
        student[1] = new_name
    if new_section != "":
        student[2] = new_section
    student[3] = get_average()
    save_students(students)
    print("Student updated and saved.")


def show_menu():
    print()
    print("===== STUDENT INFORMATION FILE SYSTEM =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student by ID")
    print("4. Update student")
    print("5. Exit")


def main():
    students = load_students()
    choice = ""
    while choice != "5":
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()