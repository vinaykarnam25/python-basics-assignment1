# Factorial Calculator
# Calculates factorial and displays step-by-step multiplication

try:
    number = int(input("Enter a number: "))

    if number < 0:
        print("Factorial not defined for negative numbers.")
    else:
        factorial = 1
        steps = ""

        for i in range(number, 0, -1):
            factorial *= i
            steps += str(i)
            if i != 1:
                steps += " x "

        print(f"{number}! = {steps} = {factorial}")

except ValueError:
    print("Invalid input! Enter an integer.")