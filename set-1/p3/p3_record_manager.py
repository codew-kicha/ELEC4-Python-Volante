# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P3 - Student Record Manager
# Date: November 28, 2026

def add_student(students):
    # title() makes "juan cruz" and "Juan Cruz" the same name
    name = input("Enter the student name to add: ").strip().title()
    if name == "":
        print("Name cannot be empty.")
    elif name in students:
        print(name, "already exists. It was not added again.")
    else:
        students.add(name)
        print(name, "was added.")


def remove_student(students):
    name = input("Enter the student name to remove: ").strip().title()
    if name in students:
        students.remove(name)
        print(name, "was removed.")
    else:
        print(name, "was not found.")


def search_student(students):
    keyword = input("Enter a name or part of a name to search: ").strip().lower()
    found = False
    names = sorted(students)
    for name in names:
        if keyword in name.lower():
            print("Found:", name)
            found = True
    if found == False:
        print("No student matches that search.")


def display_students(students):
    names = sorted(students)    # sorted() gives an alphabetical list
    if len(names) == 0:
        print("There are no students yet.")
    else:
        number = 1
        for name in names:
            print(str(number) + ". " + name)
            number = number + 1
        print("Total students:", len(names))


def show_menu():
    print()
    print("===== STUDENT RECORD MANAGER =====")
    print("1. Add student")
    print("2. Remove student")
    print("3. Search student")
    print("4. Display all students")
    print("5. Exit")


def main():
    students = set()    # a set does not allow duplicates
    choice = ""
    while choice != "5":
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            remove_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_students(students)
        elif choice == "5":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()

# A list keeps its items in order and allows duplicates, while a set has no order and
# does not allow duplicates. I used a set called "students" to store the names, so the
# same name cannot be added twice. I used lists in search_student() and
# display_students(), where sorted() turns the set into an alphabetical list that I can
# loop through and number.