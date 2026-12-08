import os
import re


# --------------------------------------------------
# Regular Expression Patterns
# --------------------------------------------------

# Email pattern
EMAIL_PATTERN = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Indian mobile number: starts with 6-9 and contains 10 digits
MOBILE_PATTERN = r'^[6-9]\d{9}$'

# URL pattern
URL_PATTERN = r'^https?://(?:www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/\S*)?$'

# Password:
# At least 8 characters, one uppercase, one lowercase, one digit, one special char
PASSWORD_PATTERN = (
    r'^(?=.*[A-Z])'
    r'(?=.*[a-z])'
    r'(?=.*\d)'
    r'(?=.*[@$!%*?&#_-])'
    r'.{8,}$'
)

# Employee ID (e.g., EMP-1001)
ID_PATTERN = r'^EMP-\d{4}$'


# --------------------------------------------------
# Validation Functions
# --------------------------------------------------

def validate_email(email):
    return re.fullmatch(EMAIL_PATTERN, email) is not None


def validate_mobile(mobile):
    return re.fullmatch(MOBILE_PATTERN, mobile) is not None


def validate_url(url):
    return re.fullmatch(URL_PATTERN, url) is not None


def validate_password(password):
    return re.fullmatch(PASSWORD_PATTERN, password) is not None


def validate_id(employee_id):
    return re.fullmatch(ID_PATTERN, employee_id) is not None


# --------------------------------------------------
# Parse & Validate Employee Record
# --------------------------------------------------

def parse_employee(record):
    employee = {}

    name_match = re.search(r'Employee:\s*(.+)', record)
    email_match = re.search(r'Email:\s*(\S+)', record)
    mobile_match = re.search(r'Mobile:\s*(\S+)', record)
    url_match = re.search(r'URL:\s*(\S+)', record)
    password_match = re.search(r'Password:\s*(\S+)', record)
    id_match = re.search(r'ID:\s*(\S+)', record)

    if name_match:
        employee["name"] = name_match.group(1).strip()
    if email_match:
        employee["email"] = email_match.group(1).strip()
    if mobile_match:
        employee["mobile"] = mobile_match.group(1).strip()
    if url_match:
        employee["url"] = url_match.group(1).strip()
    if password_match:
        employee["password"] = password_match.group(1).strip()
    if id_match:
        employee["id"] = id_match.group(1).strip()

    return employee


def validate_employee(employee):
    print("\n----------------------------------------")
    print("Employee:", employee.get("name", "Unknown"))

    email = employee.get("email")
    print(f"Email    : {'Valid' if email and validate_email(email) else 'Invalid'}")

    mobile = employee.get("mobile")
    print(f"Mobile   : {'Valid' if mobile and validate_mobile(mobile) else 'Invalid'}")

    url = employee.get("url")
    print(f"URL      : {'Valid' if url and validate_url(url) else 'Invalid'}")

    password = employee.get("password")
    print(f"Password : {'Valid' if password and validate_password(password) else 'Invalid'}")

    employee_id = employee.get("id")
    print(f"ID       : {'Valid' if employee_id and validate_id(employee_id) else 'Invalid'}")


# --------------------------------------------------
# Interactive Input & File Processing
# --------------------------------------------------

def validate_interactive_input():
    """Accept employee/student information from user input and validate each field."""
    print("\n--- Enter Employee/Student Information ---")
    employee = {
        "name": input("Name: ").strip(),
        "email": input("Email: ").strip(),
        "mobile": input("Mobile (10-digit Indian): ").strip(),
        "url": input("Profile URL: ").strip(),
        "password": input("Password: ").strip(),
        "id": input("ID (e.g. EMP-1001): ").strip(),
    }
    validate_employee(employee)


def process_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        records = re.split(r'\r?\n\s*\r?\n', content.strip())
        print("\n========== EMPLOYEE INFORMATION PARSER ==========")

        for record in records:
            employee = parse_employee(record)
            if employee:
                validate_employee(employee)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except PermissionError:
        print("Error: Permission denied.")
    except Exception as e:
        print("Unexpected error:", e)


# --------------------------------------------------
# Main Program
# --------------------------------------------------

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(base_dir, "employees.txt")

    while True:
        print("\n========== INFORMATION PARSER & VALIDATOR ==========")
        print("1. Parse and Validate Records from employees.txt")
        print("2. Enter and Validate Record Manually")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            process_file(filename)
        elif choice == "2":
            validate_interactive_input()
        elif choice == "3":
            print("Exiting parser.")
            break
        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main()
