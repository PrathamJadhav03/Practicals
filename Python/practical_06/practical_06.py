import os


class InvalidStudentDataError(Exception):
    """User-defined exception for invalid student data."""
    pass


def process_student_data(input_file, output_file):
    file = None
    result_file = None

    try:
        file = open(input_file, "r", encoding="utf-8")
        result_file = open(output_file, "w", encoding="utf-8")

        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                data = line.strip().split(",")
                if len(data) < 2 or len(data) > 5:
                    raise InvalidStudentDataError(
                        f"Line {line_number}: Invalid number of fields."
                    )

                roll_no = int(data[0])
                name = data[1].strip()
                if not name:
                    raise InvalidStudentDataError(
                        f"Line {line_number}: Student name cannot be empty."
                    )

                marks = [int(mark) for mark in data[2:] if mark.strip()]

                for mark in marks:
                    if mark < 0 or mark > 100:
                        raise InvalidStudentDataError(
                            f"Line {line_number}: Marks must be between 0 and 100."
                        )

                total = sum(marks)

                try:
                    percentage = total / len(marks)
                except ZeroDivisionError:
                    print(
                        f"Line {line_number}: Cannot calculate percentage "
                        "because no marks are available."
                    )
                    continue

                if all(mark >= 35 for mark in marks):
                    result = "PASS"
                else:
                    result = "FAIL"

                if result == "FAIL":
                    grade = "F"
                elif percentage >= 75:
                    grade = "A"
                elif percentage >= 60:
                    grade = "B"
                elif percentage >= 50:
                    grade = "C"
                else:
                    grade = "D"

                result_file.write(
                    f"Roll No: {roll_no}, "
                    f"Name: {name}, "
                    f"Total: {total}, "
                    f"Percentage: {percentage:.2f}%, "
                    f"Grade: {grade}, "
                    f"Result: {result}\n"
                )

            except ValueError:
                print(
                    f"Line {line_number}: Invalid numeric value. "
                    "Please check roll number and marks."
                )

            except InvalidStudentDataError as e:
                print("Data Error:", e)

        else:
            print("All records processed successfully.")

    except FileNotFoundError:
        print(f"Error: The input file '{input_file}' was not found.")

    except PermissionError:
        print("Error: Permission denied. Please check file permissions.")

    except IsADirectoryError:
        print(f"Error: '{input_file}' is a directory, not a file.")

    except OSError as e:
        print("File system error:", e)

    except Exception as e:
        print("Unexpected error:", e)

    else:
        print(
            f"Processing completed successfully.\n"
            f"Results have been written to '{output_file}'."
        )

    finally:
        closed_any = False
        if file is not None and not file.closed:
            file.close()
            closed_any = True
        if result_file is not None and not result_file.closed:
            result_file.close()
            closed_any = True

        if closed_any:
            print("Files closed successfully.")
        else:
            print("File resources were not opened.")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(base_dir, "students.txt")
    output_file = os.path.join(base_dir, "result.txt")
    process_student_data(input_file, output_file)
