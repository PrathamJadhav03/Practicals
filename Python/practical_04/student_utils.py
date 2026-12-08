# Global variables / constants
MIN_ATTENDANCE_REQUIRED = 75
MAX_MARKS_PER_SUBJECT = 100
records_processed = 0


def calculate_total(marks_list):
    """Return the sum of marks in marks_list."""
    if not marks_list:
        raise ValueError("Marks list cannot be empty.")
    total = 0  # Local variable
    for marks in marks_list:
        total += marks
    return total


def calculate_percentage(marks_list):
    """Calculate overall percentage across subjects."""
    if not marks_list:
        raise ValueError("Marks list cannot be empty.")
    total_marks = calculate_total(marks_list)
    percentage = (total_marks / (len(marks_list) * MAX_MARKS_PER_SUBJECT)) * 100
    return percentage


def calculate_grade(percentage):
    """Determine grade using a nested helper function (closure)."""
    def determine_grade():
        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "F"

    return determine_grade()


def get_max_min_marks(marks_list):
    """Return (maximum_mark, minimum_mark) from marks_list."""
    if not marks_list:
        raise ValueError("Marks list cannot be empty.")
    return max(marks_list), min(marks_list)


def check_attendance_eligibility(classes_attended, total_classes):
    """Return (is_eligible, attendance_percentage) based on MIN_ATTENDANCE_REQUIRED."""
    if total_classes <= 0:
        raise ValueError("Total classes must be greater than zero.")
    if classes_attended < 0 or classes_attended > total_classes:
        raise ValueError("Attended classes must be between 0 and total classes.")
    attendance_percentage = (classes_attended / total_classes) * 100
    is_eligible = attendance_percentage >= MIN_ATTENDANCE_REQUIRED
    return is_eligible, attendance_percentage


def increment_processed_count():
    """Demonstrate modifying a global variable from inside a function."""
    global records_processed
    records_processed += 1
    return records_processed
