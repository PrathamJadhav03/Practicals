# Practical 14: Online Course Management System with Authentication (Django)

## Features
- Separate login facilities for **Students** (`/login/student/`) and **Administrators** (`/login/admin/`)
- Student registration with email uniqueness and password validation
- Role-based authorization:
  - **Admin (`is_staff=True`)**: Create, update, and delete courses
  - **Student (`is_staff=False`)**: Browse courses, enroll in available courses (respecting `max_students`), and view enrolled courses
- Custom Django form validation (`CourseForm` and `RegisterForm`)

## Setup & Run Instructions
```bash
pip install -r requirements.txt
cd course_project
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser   # Creates an Administrator account
python manage.py test
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.
