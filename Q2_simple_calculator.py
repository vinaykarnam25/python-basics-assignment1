# Basic Arithmetic Calculator
# Performs arithmetic operations on two numbers

try:
    first_number = float(input("Enter first number: "))
    second_number = float(input("Enter second number: "))

    print("\n--- CALCULATION RESULTS ---")
    print(f"{first_number} + {second_number} = {first_number + second_number}")
    print(f"{first_number} - {second_number} = {first_number - second_number}")
    print(f"{first_number} * {second_number} = {first_number * second_number}")

    if second_number != 0:
        print(f"{first_number} / {second_number} = {round(first_number / second_number, 2)}")
        print(f"{first_number} % {second_number} = {first_number % second_number}")
    else:
        print("Division and modulus cannot be performed (division by zero).")

    print(f"{first_number} ^ {second_number} = {first_number ** second_number}")

except ValueError:
    print("Invalid input! Please enter numeric values only.")