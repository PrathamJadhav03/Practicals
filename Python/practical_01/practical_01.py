def get_valid_marks(subject_number):
    """Accept and validate marks between 0 and 100 for a subject."""
    while True:
        try:
            mark = float(input(f"Enter marks for Subject {subject_number} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    name = input("Enter student name: ").strip().title()
    while not name:
        name = input("Name cannot be empty. Enter student name: ").strip().title()

    roll_no = input("Enter roll number: ").strip().upper()
    while not roll_no:
        roll_no = input("Roll number cannot be empty. Enter roll number: ").strip().upper()

    marks = [get_valid_marks(i) for i in range(1, 6)]

    total = sum(marks)
    percentage = total / 5

    subject_pass = all(mark >= 35 for mark in marks)
    overall_pass = percentage >= 40

    if subject_pass and overall_pass:
        result = "PASS"
        if percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        else:
            grade = "D"
    else:
        result = "FAIL"
        grade = "F"

    print("\n========== STUDENT RESULT ==========")
    print(f"Name       : {name}")
    print(f"Roll Number: {roll_no}")

    for i, mark in enumerate(marks, start=1):
        print(f"Subject {i}  : {mark:.2f}")

    print("------------------------------------")
    print(f"Total      : {total:.2f} / 500")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")
    print(f"Result     : {result}")


if __name__ == "__main__":
    main()
