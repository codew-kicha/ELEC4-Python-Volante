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

