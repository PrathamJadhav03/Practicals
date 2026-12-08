import student_utils


def get_student_inputs():
    """Collect student name, 5 subject marks, and attendance details."""
    student_name = input("Enter student name [Pratham Jadhav]: ").strip() or "Pratham Jadhav"

    marks_input = input("Enter marks separated by spaces [85 90 78 92 88]: ").strip()
    if marks_input:
        subject_marks = [float(m) for m in marks_input.split()]
    else:
        subject_marks = [85, 90, 78, 92, 88]

    for mark in subject_marks:
        if mark < 0 or mark > student_utils.MAX_MARKS_PER_SUBJECT:
            raise ValueError(
                f"Each mark must be between 0 and {student_utils.MAX_MARKS_PER_SUBJECT}."
            )

    attended_raw = input("Enter classes attended [45]: ").strip()
    total_raw = input("Enter total classes [50]: ").strip()
    attended_classes = int(attended_raw) if attended_raw else 45
    total_classes = int(total_raw) if total_raw else 50

    return student_name, subject_marks, attended_classes, total_classes


def main():
    print("Welcome to the Student Management System")

    # Demonstrating local vs. global variable shadowing
    MIN_ATTENDANCE_REQUIRED = 80  # Local variable shadowing module global
    print(f"Module global MIN_ATTENDANCE_REQUIRED: {student_utils.MIN_ATTENDANCE_REQUIRED}%")
    print(f"Local shadowed MIN_ATTENDANCE_REQUIRED : {MIN_ATTENDANCE_REQUIRED}%\n")

    try:
        student_name, subject_marks, attended_classes, total_classes = get_student_inputs()

        total_marks = student_utils.calculate_total(subject_marks)
        percentage = student_utils.calculate_percentage(subject_marks)
        grade = student_utils.calculate_grade(percentage)
        max_marks, min_marks = student_utils.get_max_min_marks(subject_marks)
        is_eligible, attendance_percentage = student_utils.check_attendance_eligibility(
            attended_classes, total_classes
        )
        processed = student_utils.increment_processed_count()

        print(f"\nStudent Name          : {student_name}")
        print(f"Subject Marks         : {subject_marks}")
        print(f"Total Marks           : {total_marks}")
        print(f"Percentage            : {percentage:.2f}%")
        print(f"Grade                 : {grade}")
        print(f"Maximum Marks         : {max_marks}")
        print(f"Minimum Marks         : {min_marks}")
        print(f"Attendance Eligibility: {'Eligible' if is_eligible else 'Not Eligible'}")
        print(f"Attendance Percentage : {attendance_percentage:.2f}%")
        print(f"Records Processed     : {processed}")
    except ValueError as e:
        print(f"Input Error: {e}")


if __name__ == "__main__":
    main()
