# Student Grade Evaluation System
# Calculates total marks, percentage, grade and pass/fail result

try:
    print("Enter marks for 5 subjects (out of 100):")

    subject_marks = []
    for subject_number in range(1, 6):
        mark = float(input(f"Subject {subject_number}: "))

        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")

        subject_marks.append(mark)

    total_marks_obtained = sum(subject_marks)
    percentage_score = total_marks_obtained / 5

    # Grade classification
    if percentage_score >= 90:
        grade = "A+ (Outstanding)"
    elif percentage_score >= 80:
        grade = "A (Excellent)"
    elif percentage_score >= 70:
        grade = "B (Good)"
    elif percentage_score >= 60:
        grade = "C (Average)"
    elif percentage_score >= 50:
        grade = "D (Pass)"
    else:
        grade = "F (Fail)"

    # Pass condition: each subject >= 40
    result_status = "PASS" if all(m >= 40 for m in subject_marks) else "FAIL"

    print("\n--- RESULT SUMMARY ---")
    print("Total Marks :", total_marks_obtained, "/ 500")
    print("Percentage  :", round(percentage_score, 2), "%")
    print("Grade       :", grade)
    print("Result      :", result_status)

except ValueError as error:
    print("Input Error:", error)