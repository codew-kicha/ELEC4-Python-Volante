# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P2 - Main program that uses student_utils
# Date: November 28, 2026

import student_utils                         
from student_utils import determine_status    
import datetime                               


def get_grade(number):
    grade = input("Enter grade " + str(number) + " (0-100): ")
    while not grade.isdigit() or int(grade) > 100:
        print("Invalid grade! Enter a number from 0 to 100.")
        grade = input("Enter grade " + str(number) + " (0-100): ")
    return int(grade)


def main():
    name = input("Enter student name: ")

    grades = []
    for number in range(1, 6):
        grades.append(get_grade(number))

    average = student_utils.calculate_average(grades)   
    highest = student_utils.get_highest(grades)
    lowest = student_utils.get_lowest(grades)
    status = determine_status(grades)                   

    now = datetime.datetime.now()                       
    print()
    print("===== GRADE REPORT =====")
    print("Student:", name)
    print("Report generated:", now.strftime("%B %d, %Y %I:%M %p"))
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Status:", status)


main()