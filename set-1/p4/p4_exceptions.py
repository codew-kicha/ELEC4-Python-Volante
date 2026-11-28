# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P4 - Safe Menu Program
# Date: November 28, 2026

def divide_numbers():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        result = first / second
    except ValueError:
        print("Error: please enter numbers only.")
    except ZeroDivisionError:
        print("Error: you cannot divide by zero.")
    else:
        print("Result:", result)
    finally:
        print("Division finished.")


def open_file():
    file_name = input("Enter the file name: ")
    try:
        file = open(file_name, "r")
        contents = file.read()
    except FileNotFoundError:
        print("Error: the file was not found.")
    else:
        print("----- Contents of", file_name, "-----")
        print(contents)
        file.close()
    finally:
        print("Open file finished.")


def show_menu():
    print()
    print("===== SAFE MENU PROGRAM =====")
    print("1. Divide two numbers")
    print("2. Open a file")
    print("3. Exit")


def main():
    choice = ""
    while choice != "3":
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()