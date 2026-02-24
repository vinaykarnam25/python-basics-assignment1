# Number Pattern Printer
# Prints different numeric patterns based on user choice

try:
    height = int(input("Enter height of pattern: "))
    print("\nChoose Pattern:")
    print("1. Increasing Numbers")
    print("2. Repeated Row Numbers")
    print("3. Reverse Decreasing")
    print("4. Palindrome Pyramid")

    choice = int(input("Enter choice: "))

    print()

    if height <= 0:
        print("Height must be positive.")

    elif choice == 1:
        # Pattern 1
        for i in range(1, height + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 2:
        # Pattern 2
        for i in range(1, height + 1):
            for j in range(i):
                print(i, end=" ")
            print()

    elif choice == 3:
        # Pattern 3
        for i in range(height, 0, -1):
            for j in range(i, 0, -1):
                print(j, end=" ")
            print()

    elif choice == 4:
        # Pattern 4
        for i in range(1, height + 1):
            for j in range(1, i + 1):
                print(j, end="")
            for j in range(i - 1, 0, -1):
                print(j, end="")
            print()

    else:
        print("Invalid pattern choice.")

except ValueError:
    print("Invalid input! Please enter numeric values.")