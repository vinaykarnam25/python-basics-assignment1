# Student Bio Card Generator
# Displays personal details in a formatted card layout

try:
    # Collecting user information
    student_name = input("Enter your Name: ")
    student_age = int(input("Enter your Age: "))
    course_name = input("Enter your Course: ")
    college_name = input("Enter your College: ")
    email_address = input("Enter your Email: ")

    # Displaying formatted card
    print("\n" + "=" * 40)
    print("           STUDENT BIO CARD")
    print("=" * 40)
    print(f"Name    : {student_name}")
    print(f"Age     : {student_age} years")
    print(f"Course  : {course_name}")
    print(f"College : {college_name}")
    print(f"Email   : {email_address}")
    print("=" * 40)

except ValueError:
    print("Invalid input! Age must be a number.")