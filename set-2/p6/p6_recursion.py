# Name: King Charles Arwin C. Volante
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def get_number(prompt, smallest, largest):
    text = input(prompt)
    while not text.isdigit() or int(text) < smallest or int(text) > largest:
        print("Invalid! Enter a whole number from", smallest, "to", largest)
        text = input(prompt)
    return int(text)


def show_menu():
    print()
    print("===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of numbers from 1 to n")
    print("4. Search a list")
    print("5. Exit")


def main():
    choice = ""
    while choice != "5":
        show_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            n = get_number("Enter n (0 to 500): ", 0, 500)
            print(str(n) + "! =", factorial(n))
        elif choice == "2":
            n = get_number("Enter n (1 to 30): ", 1, 30)
            terms = ""
            for i in range(1, n + 1):
                terms = terms + str(fibonacci(i)) + " "
            print("First", n, "terms:", terms)
            print("Fibonacci number", n, "is", fibonacci(n))
        elif choice == "3":
            n = get_number("Enter n (0 to 500): ", 0, 500)
            print("Sum of 1 to", n, "is", sum_numbers(n))
        elif choice == "4":
            items = input("Enter the items separated by spaces: ").split()
            target = input("Enter the item to search for: ").strip()
            print("Found:", search(items, target))
        elif choice == "5":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()