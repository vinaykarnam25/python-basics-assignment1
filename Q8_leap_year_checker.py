# Leap Year Detection Program
# Determines if a year is leap year with explanation

try:
    year_input = int(input("Enter a year: "))

    if year_input % 4 != 0:
        explanation = "NOT a leap year (not divisible by 4)"
    elif year_input % 100 != 0:
        explanation = "Leap year (divisible by 4 but not 100)"
    elif year_input % 400 == 0:
        explanation = "Leap year (divisible by 400)"
    else:
        explanation = "NOT a leap year (divisible by 100 but not 400)"

    print(f"{year_input} is {explanation}")

except ValueError:
    print("Please enter a valid year number.")