# Sum and Average Calculator
# Calculates sum, average, maximum and minimum from user inputs

try:
    count = int(input("How many numbers do you want to enter? "))

    if count <= 0:
        print("Count must be positive.")
    else:
        numbers = []

        for i in range(1, count + 1):
            value = float(input(f"Enter number {i}: "))
            numbers.append(value)

        total_sum = sum(numbers)
        average = total_sum / count
        maximum = max(numbers)
        minimum = min(numbers)

        print("\n--- RESULT ---")
        print("Sum     :", total_sum)
        print("Average :", round(average, 2))
        print("Maximum :", maximum)
        print("Minimum :", minimum)

except ValueError:
    print("Invalid input! Please enter numeric values.")