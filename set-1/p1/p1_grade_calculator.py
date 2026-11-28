# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P1 - Student Grade Calculator
# Date: November 28, 2026

# Global variable: it is outside every function, so all functions can use it
PASSING_AVERAGE = 75


def get_grade(number):
    # Ask for one grade and keep asking until it is a whole number from 0 to 100
    grade = input("Enter grade " + str(number) + " (0-100): ")
    while not grade.isdigit() or int(grade) > 100:
        print("Invalid grade! Enter a number from 0 to 100.")
        grade = input("Enter grade " + str(number) + " (0-100): ")
    return int(grade)


def enter_grades():
    # Ask for the grades of 5 subjects and return them as a list
    grades = []
    for number in range(1, 6):
        grade = get_grade(number)
        grades.append(grade)
    return grades


def compute_average(grades):
    total = sum(grades)
    return total / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(grades):
    average = compute_average(grades)
    if average >= PASSING_AVERAGE:
        return "PASSED"
    else:
        return "FAILED"

def view_results(name, grades):
    # Only this function prints the results
    if len(grades) == 0:
        print("No grades yet. Choose option 1 first.")
    else:
        print("Student:", name)
        print("Grades:", grades)
        print("Average:", round(compute_average(grades), 2))
        print("Highest:", get_highest(grades))
        print("Lowest:", get_lowest(grades))
        print("Status:", get_status(grades))


def show_menu():
    print()
    print("===== STUDENT GRADE CALCULATOR =====")
    print("1. Enter grades")
    print("2. View results")
    print("3. Exit")


def main():
    student_name = ""
    grades = []
    choice = ""
    while choice != "3":
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            student_name = input("Enter student name: ")
            grades = enter_grades()
        elif choice == "2":
            view_results(student_name, grades)
        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()

# A local variable is created inside a function and can only be used inside that function.
# In my program, "total" in compute_average() and "grade" in get_grade() are local
# variables, so they disappear when their function ends. A global variable is created
# outside of every function and can be used by all of them. PASSING_AVERAGE is global
# because get_status() reads it, so I can change the passing grade in one place.
