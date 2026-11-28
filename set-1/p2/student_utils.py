# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P2 - Custom Module (student_utils)
# Date: November 28, 2026

PASSING_AVERAGE = 75


def calculate_average(grades):
    return sum(grades) / len(grades)


def determine_status(grades):
    average = calculate_average(grades)
    if average >= PASSING_AVERAGE:
        return "PASSED"
    else:
        return "FAILED"


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)
