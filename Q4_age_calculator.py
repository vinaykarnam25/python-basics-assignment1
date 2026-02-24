# Age Calculation Utility
# Calculates age in years, months, days, hours, minutes

from datetime import datetime

try:
    birth_year = int(input("Enter your Birth Year: "))
    current_year = datetime.now().year

    calculated_age = current_year - birth_year

    if calculated_age < 0:
        print("Birth year cannot be in the future.")
    else:
        print("\n--- AGE DETAILS ---")
        print("Age (Years)   :", calculated_age)
        print("Age (Months)  :", calculated_age * 12)
        print("Age (Days)    :", calculated_age * 365)
        print("Age (Hours)   :", calculated_age * 365 * 24)
        print("Age (Minutes) :", calculated_age * 365 * 24 * 60)
        print("Years to 100  :", 100 - calculated_age)

except ValueError:
    print("Invalid input! Please enter a valid year.")