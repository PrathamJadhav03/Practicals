"""
Practical 10: MongoDB Student Database
Using Python and MongoDB, create a Student database and perform CRUD operations.
Store student ID, name, course, semester, marks and contact information.
Implement operations to insert, display, search, update and delete student records.
"""

import re
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, PyMongoError


# --------------------------------------------------
# MongoDB Connection
# --------------------------------------------------

def connect_to_db():
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")
        db = client["StudentDB"]
        return client, db
    except ConnectionFailure:
        print("Error: Could not connect to MongoDB server.")
        print("Make sure MongoDB is running on localhost:27017")
        return None, None


def display_student_record(student):
    """Print a formatted student document."""
    print("\n----------------------------------------")
    print(f"Student ID : {student['student_id']}")
    print(f"Name       : {student['name']}")
    print(f"Course     : {student['course']}")
    print(f"Semester   : {student['semester']}")

    print("Marks:")
    for subject, mark in student["marks"].items():
        print(f"  {subject}: {mark}")

    print("Contact:")
    print(f"  Email   : {student['contact']['email']}")
    print(f"  Phone   : {student['contact']['phone']}")
    print(f"  Address : {student['contact']['address']}")


# --------------------------------------------------
# CRUD Operations
# --------------------------------------------------

def insert_student(collection):
    """Insert a new student record."""
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    if collection.find_one({"student_id": student_id}):
        print(f"Student with ID {student_id} already exists.")
        return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    semester = int(input("Enter Semester: "))
    if semester < 1:
        raise ValueError("Semester must be at least 1.")

    marks = {}
    num_subjects = int(input("Enter number of subjects: "))
    if num_subjects < 1:
        raise ValueError("Number of subjects must be at least 1.")

    for i in range(1, num_subjects + 1):
        subject = input(f"Enter Subject {i} name: ").strip()
        mark = float(input(f"Enter marks for {subject} (0-100): "))
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")
        marks[subject] = mark

    contact = {
        "email": input("Enter Email: ").strip(),
        "phone": input("Enter Phone Number: ").strip(),
        "address": input("Enter Address: ").strip()
    }

    student = {
        "student_id": student_id,
        "name": name,
        "course": course,
        "semester": semester,
        "marks": marks,
        "contact": contact
    }

    result = collection.insert_one(student)
    print(f"Student inserted successfully. Document ID: {result.inserted_id}")


def display_all_students(collection):
    """Display all student records."""
    students = collection.find()
    count = 0

    for student in students:
        count += 1
        display_student_record(student)

    if count == 0:
        print("No students found in the database.")
    else:
        print(f"\nTotal students: {count}")


def search_student(collection):
    """Search for students by ID or name."""
    print("\nSearch by:")
    print("1. Student ID")
    print("2. Student Name")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        student_id = input("Enter Student ID: ").strip()
        cursor = collection.find({"student_id": student_id})
    elif choice == "2":
        name = input("Enter Student Name: ").strip()
        cursor = collection.find(
            {"name": {"$regex": re.escape(name), "$options": "i"}}
        )
    else:
        print("Invalid choice.")
        return

    matches = list(cursor)
    if matches:
        print(f"\n--- Found {len(matches)} Student(s) ---")
        for student in matches:
            display_student_record(student)
    else:
        print("Student not found.")


def update_student(collection):
    """Update a student record."""
    student_id = input("Enter Student ID to update: ").strip()
    student = collection.find_one({"student_id": student_id})

    if not student:
        print("Student not found.")
        return

    print(f"\nUpdating record for: {student['name']}")
    print("Leave blank to keep the current value.\n")

    name = input(f"Name [{student['name']}]: ").strip() or student["name"]
    course = input(f"Course [{student['course']}]: ").strip() or student["course"]
    semester_input = input(f"Semester [{student['semester']}]: ").strip()
    semester = int(semester_input) if semester_input else student["semester"]
    if semester < 1:
        raise ValueError("Semester must be at least 1.")

    marks = dict(student["marks"])
    update_marks = input("Update marks? (y/n): ").strip().lower()
    if update_marks == "y":
        for subject, current_mark in marks.items():
            mark_input = input(f"  {subject} [{current_mark}]: ").strip()
            if mark_input:
                new_mark = float(mark_input)
                if new_mark < 0 or new_mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")
                marks[subject] = new_mark

    email = input(f"Email [{student['contact']['email']}]: ").strip() or student["contact"]["email"]
    phone = input(f"Phone [{student['contact']['phone']}]: ").strip() or student["contact"]["phone"]
    address = input(f"Address [{student['contact']['address']}]: ").strip() or student["contact"]["address"]

    updated_data = {
        "$set": {
            "name": name,
            "course": course,
            "semester": semester,
            "marks": marks,
            "contact.email": email,
            "contact.phone": phone,
            "contact.address": address
        }
    }

    result = collection.update_one(
        {"student_id": student_id},
        updated_data
    )

    if result.modified_count > 0:
        print("Student record updated successfully.")
    else:
        print("No changes were made.")


def delete_student(collection):
    """Delete a student record."""
    student_id = input("Enter Student ID to delete: ").strip()
    student = collection.find_one({"student_id": student_id})

    if not student:
        print("Student not found.")
        return

    confirm = input(
        f"Are you sure you want to delete '{student['name']}'? (y/n): "
    ).strip()

    if confirm.lower() == "y":
        result = collection.delete_one({"student_id": student_id})
        if result.deleted_count > 0:
            print("Student record deleted successfully.")
        else:
            print("Error: Could not delete the record.")
    else:
        print("Deletion cancelled.")


# --------------------------------------------------
# Main Menu
# --------------------------------------------------

def main():
    client, db = connect_to_db()
    if db is None:
        return

    collection = db["students"]

    try:
        while True:
            print("\n========== STUDENT DATABASE (MongoDB) ==========")
            print("1. Insert Student")
            print("2. Display All Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    insert_student(collection)
                elif choice == "2":
                    display_all_students(collection)
                elif choice == "3":
                    search_student(collection)
                elif choice == "4":
                    update_student(collection)
                elif choice == "5":
                    delete_student(collection)
                elif choice == "6":
                    print("Exiting program. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")

            except PyMongoError as e:
                print(f"Database error: {e}")
            except ValueError as e:
                print(f"Input error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
    finally:
        if client is not None:
            client.close()


if __name__ == "__main__":
    main()
