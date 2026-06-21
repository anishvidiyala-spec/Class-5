import math

# Addition
def add(a, b):
    return a + b

# Subtraction
def subtract(a, b):
    return a - b

# Multiplication
def multiply(a, b):
    return a * b

# Division
def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

# Power function with default exponent
def power(base, exponent=2):
    return base ** exponent

# Square root
def square_root(num):
    return math.sqrt(num)

# Round up
def round_up(num):
    return math.ceil(num)

# Round down
def round_down(num):
    return math.floor(num)

# Get two numbers from user
def get_numbers():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    return num1, num2

# Display result
def display_result(result):
    print("Result:", result)

# Menu loop
while True:
    print("\n===== Calculator Menu =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Round Up")
    print("8. Round Down")
    print("9. Exit")

    choice = input("Enter your choice (1-9): ")

    if choice == "1":
        a, b = get_numbers()
        display_result(add(a, b))

    elif choice == "2":
        a, b = get_numbers()
        display_result(subtract(a, b))

    elif choice == "3":
        a, b = get_numbers()
        display_result(multiply(a, b))

    elif choice == "4":
        a, b = get_numbers()
        display_result(divide(a, b))

    elif choice == "5":
        base = float(input("Enter base: "))
        exponent = input("Enter exponent (press Enter for default 2): ")

        if exponent == "":
            result = power(base=base)
        else:
            result = power(base=base, exponent=float(exponent))

        display_result(result)

    elif choice == "6":
        num = float(input("Enter a number: "))
        display_result(square_root(num))

    elif choice == "7":
        num = float(input("Enter a number: "))
        display_result(round_up(num))

    elif choice == "8":
        num = float(input("Enter a number: "))
        display_result(round_down(num))

    elif choice == "9":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 9.")