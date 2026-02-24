# Multiplication Table Generator
# Displays multiplication table for given number and range

try:
    number = int(input("Enter number: "))
    end_range = int(input("Enter range (end): "))

    if end_range <= 0:
        print("Range must be positive.")
    else:
        print(f"\nMultiplication Table of {number}")
        for i in range(1, end_range + 1):
            print(f"{number} x {i} = {number * i}")

except ValueError:
    print("Invalid input! Enter integers only.")