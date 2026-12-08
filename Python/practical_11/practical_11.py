"""
Practical 11: Employee Database with Advanced Queries
Develop a Python-MongoDB application for employee management.
Perform queries such as employees belonging to a particular department,
salary greater than a specified amount, employees joining within a date range,
sorting by salary and displaying selected fields. Handle database errors appropriately.
"""

import re
from datetime import datetime
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.errors import ConnectionFailure, DuplicateKeyError, OperationFailure, PyMongoError


# --------------------------------------------------
# MongoDB Connection
# --------------------------------------------------

def connect_to_db():
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")
        db = client["EmployeeDB"]
        return client, db
    except ConnectionFailure:
        print("Error: Could not connect to MongoDB server.")
        print("Make sure MongoDB is running on localhost:27017")
        return None, None


# --------------------------------------------------
# Insert Sample Data
# --------------------------------------------------

def insert_sample_data(collection):
    """Insert sample employee records if the collection is empty."""
    collection.create_index("emp_id", unique=True)

    if collection.count_documents({}) > 0:
        print("Sample data already exists.")
        return

    employees = [
        {
            "emp_id": "E001",
            "name": "Rahul Sharma",
            "department": "IT",
            "salary": 55000,
            "joining_date": datetime(2022, 3, 15),
            "email": "rahul.sharma@company.com",
            "phone": "9876543210"
        },
        {
            "emp_id": "E002",
            "name": "Priya Patel",
            "department": "HR",
            "salary": 45000,
            "joining_date": datetime(2021, 7, 20),
            "email": "priya.patel@company.com",
            "phone": "9876543211"
        },
        {
            "emp_id": "E003",
            "name": "Amit Desai",
            "department": "Finance",
            "salary": 65000,
            "joining_date": datetime(2020, 1, 10),
            "email": "amit.desai@company.com",
            "phone": "9876543212"
        },
        {
            "emp_id": "E004",
            "name": "Sneha Kulkarni",
            "department": "IT",
            "salary": 60000,
            "joining_date": datetime(2023, 5, 1),
            "email": "sneha.kulkarni@company.com",
            "phone": "9876543213"
        },
        {
            "emp_id": "E005",
            "name": "Rohan Joshi",
            "department": "Marketing",
            "salary": 50000,
            "joining_date": datetime(2022, 11, 25),
            "email": "rohan.joshi@company.com",
            "phone": "9876543214"
        },
        {
            "emp_id": "E006",
            "name": "Anita More",
            "department": "Finance",
            "salary": 70000,
            "joining_date": datetime(2019, 6, 15),
            "email": "anita.more@company.com",
            "phone": "9876543215"
        },
        {
            "emp_id": "E007",
            "name": "Vikram Singh",
            "department": "IT",
            "salary": 72000,
            "joining_date": datetime(2021, 2, 10),
            "email": "vikram.singh@company.com",
            "phone": "9876543216"
        },
        {
            "emp_id": "E008",
            "name": "Pooja Nair",
            "department": "HR",
            "salary": 48000,
            "joining_date": datetime(2023, 9, 1),
            "email": "pooja.nair@company.com",
            "phone": "9876543217"
        }
    ]

    result = collection.insert_many(employees)
    print(f"Inserted {len(result.inserted_ids)} sample employee records.")


# --------------------------------------------------
# Query Functions
# --------------------------------------------------

def employees_by_department(collection):
    """Find employees belonging to a particular department."""
    department = input("Enter department name: ").strip()
    if not department:
        print("Department cannot be empty.")
        return

    employees = collection.find(
        {"department": {"$regex": f"^{re.escape(department)}$", "$options": "i"}}
    )

    count = 0
    print(f"\n--- Employees in {department} Department ---")
    for emp in employees:
        count += 1
        print(f"  {emp['emp_id']} | {emp['name']} | Salary: ₹{emp['salary']}")

    if count == 0:
        print("No employees found in this department.")
    else:
        print(f"Total: {count} employee(s)")


def employees_by_salary(collection):
    """Find employees with salary greater than a specified amount."""
    salary = float(input("Enter minimum salary: "))
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    employees = collection.find({"salary": {"$gt": salary}})

    count = 0
    print(f"\n--- Employees with Salary > ₹{salary} ---")
    for emp in employees:
        count += 1
        print(
            f"  {emp['emp_id']} | {emp['name']} | "
            f"{emp['department']} | Salary: ₹{emp['salary']}"
        )

    if count == 0:
        print("No employees found with the specified salary criteria.")
    else:
        print(f"Total: {count} employee(s)")


def employees_by_date_range(collection):
    """Find employees who joined within a date range."""
    start_date_str = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date_str = input("Enter end date (YYYY-MM-DD): ").strip()

    try:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    if start_date > end_date:
        print("Error: Start date cannot be after end date.")
        return

    employees = collection.find({
        "joining_date": {
            "$gte": start_date,
            "$lte": end_date
        }
    })

    count = 0
    print(f"\n--- Employees who joined between {start_date_str} and {end_date_str} ---")
    for emp in employees:
        count += 1
        joining = emp["joining_date"].strftime("%Y-%m-%d")
        print(f"  {emp['emp_id']} | {emp['name']} | Joined: {joining}")

    if count == 0:
        print("No employees found in the specified date range.")
    else:
        print(f"Total: {count} employee(s)")


def sort_by_salary(collection):
    """Display employees sorted by salary (ascending/descending)."""
    print("Sort order:")
    print("1. Ascending")
    print("2. Descending")

    order_choice = input("Enter choice: ").strip()
    if order_choice == "1":
        sort_order = ASCENDING
        order_name = "Ascending"
    elif order_choice == "2":
        sort_order = DESCENDING
        order_name = "Descending"
    else:
        print("Invalid choice.")
        return

    employees = collection.find().sort("salary", sort_order)

    print(f"\n--- Employees Sorted by Salary ({order_name}) ---")
    for emp in employees:
        print(
            f"  {emp['emp_id']} | {emp['name']} | "
            f"{emp['department']} | Salary: ₹{emp['salary']}"
        )


def display_selected_fields(collection):
    """Display selected fields (projection)."""
    print("\nDisplaying: Employee ID, Name, Department only (Projection)")

    employees = collection.find(
        {},
        {"_id": 0, "emp_id": 1, "name": 1, "department": 1}
    )

    for emp in employees:
        print(f"  {emp['emp_id']} | {emp['name']} | {emp['department']}")


def add_employee(collection):
    """Add a new employee record."""
    emp_id = input("Enter Employee ID: ").strip()
    if not emp_id:
        print("Employee ID cannot be empty.")
        return

    name = input("Enter Name: ").strip()
    department = input("Enter Department: ").strip()
    salary = float(input("Enter Salary: "))
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    joining_date_str = input("Enter Joining Date (YYYY-MM-DD): ").strip()
    try:
        joining_date = datetime.strptime(joining_date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    email = input("Enter Email: ").strip()
    phone = input("Enter Phone: ").strip()

    employee = {
        "emp_id": emp_id,
        "name": name,
        "department": department,
        "salary": salary,
        "joining_date": joining_date,
        "email": email,
        "phone": phone
    }

    collection.insert_one(employee)
    print("Employee added successfully.")


# --------------------------------------------------
# Main Menu
# --------------------------------------------------

def main():
    client, db = connect_to_db()
    if db is None:
        return

    collection = db["employees"]

    try:
        insert_sample_data(collection)

        while True:
            print("\n========== EMPLOYEE DATABASE (Advanced Queries) ==========")
            print("1. Employees by Department")
            print("2. Employees with Salary Greater Than")
            print("3. Employees by Joining Date Range")
            print("4. Sort Employees by Salary")
            print("5. Display Selected Fields")
            print("6. Add New Employee")
            print("7. Exit")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    employees_by_department(collection)
                elif choice == "2":
                    employees_by_salary(collection)
                elif choice == "3":
                    employees_by_date_range(collection)
                elif choice == "4":
                    sort_by_salary(collection)
                elif choice == "5":
                    display_selected_fields(collection)
                elif choice == "6":
                    add_employee(collection)
                elif choice == "7":
                    print("Exiting program. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")

            except DuplicateKeyError:
                print("Database error: An employee with this ID already exists.")
            except OperationFailure as e:
                print(f"Database operation failed: {e}")
            except PyMongoError as e:
                print(f"Database error: {e}")
            except ValueError as e:
                print(f"Input error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
    except PyMongoError as e:
        print(f"Database setup error: {e}")
    finally:
        if client is not None:
            client.close()


if __name__ == "__main__":
    main()
