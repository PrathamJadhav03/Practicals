employees = [
    {"id": 101, "name": "Rahul", "department": "IT", "salary": 55000},
    {"id": 102, "name": "Priya", "department": "HR", "salary": 45000},
    {"id": 103, "name": "Amit", "department": "Finance", "salary": 65000},
    {"id": 104, "name": "Sneha", "department": "IT", "salary": 60000},
    {"id": 105, "name": "Rohan", "department": "Marketing", "salary": 50000},
]

# Tuple storing immutable employee IDs
employee_ids = tuple(emp["id"] for emp in employees)

# Dictionary comprehension mapping employee ID -> employee record
employee_lookup = {emp["id"]: emp for emp in employees}


def display_employees():
    """Display all employees using range()."""
    if not employees:
        print("No employee records available.")
        return

    print("\nEmployee Details:")
    for idx in range(len(employees)):
        emp = employees[idx]
        print(
            f"{idx + 1}. ID: {emp['id']}, "
            f"Name: {emp['name']}, "
            f"Department: {emp['department']}, "
            f"Salary: ₹{emp['salary']}"
        )


def search_employee():
    """Search employee by ID (using tuple/dict) or by name (list comprehension)."""
    query = input("Enter employee ID or name to search: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return

    if query.isdigit():
        emp_id = int(query)
        if emp_id in employee_ids:
            emp = employee_lookup[emp_id]
            print("\nEmployee Found (by ID):")
            print(emp)
        else:
            print(f"No employee found with ID {emp_id}.")
        return

    result = [
        emp for emp in employees
        if query.lower() in emp["name"].lower()
    ]
    if result:
        print("\nEmployee(s) Found (by Name):")
        for emp in result:
            print(emp)
    else:
        print("Employee not found.")


def highest_salary_employee():
    """Find employee(s) earning the highest salary."""
    if not employees:
        print("No employee records available.")
        return

    top_salary = max(emp["salary"] for emp in employees)
    top_earners = [emp for emp in employees if emp["salary"] == top_salary]

    print(f"\nHighest Salary: ₹{top_salary}")
    for emp in top_earners:
        print(f"  Name: {emp['name']}, Department: {emp['department']}")


def unique_departments():
    """Display unique departments using a set comprehension."""
    departments = {emp["department"] for emp in employees}
    print("\nUnique Departments:")
    for department in sorted(departments):
        print(f"  - {department}")


def average_salary():
    """Calculate and display average salary."""
    if not employees:
        print("No employee records available.")
        return None

    salaries = [emp["salary"] for emp in employees]
    avg = sum(salaries) / len(salaries)
    print(f"\nAverage Salary: ₹{avg:.2f}")
    return avg


def above_average_employees():
    """Display employees earning above average using dictionary comprehension."""
    if not employees:
        print("No employee records available.")
        return

    salaries = [emp["salary"] for emp in employees]
    avg = sum(salaries) / len(salaries)

    above_avg_map = {
        emp["name"]: emp["salary"]
        for emp in employees
        if emp["salary"] > avg
    }

    print(f"\nAverage Salary: ₹{avg:.2f}")
    print("Employees earning above average:")
    for name, salary in above_avg_map.items():
        print(f"  {name}: ₹{salary}")


def main():
    while True:
        print("\n========== Employee Data Analyzer ==========")
        print(f"Registered Employee IDs: {employee_ids}")
        print("1. Display all employees")
        print("2. Search an employee (by ID or Name)")
        print("3. Find employee with highest salary")
        print("4. Display unique departments")
        print("5. Calculate average salary")
        print("6. Employees earning above average salary")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_employees()
        elif choice == "2":
            search_employee()
        elif choice == "3":
            highest_salary_employee()
        elif choice == "4":
            unique_departments()
        elif choice == "5":
            average_salary()
        elif choice == "6":
            above_average_employees()
        elif choice == "7":
            print("Program ended.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
