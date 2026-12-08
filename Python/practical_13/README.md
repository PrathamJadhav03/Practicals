# Practical 13: Student Management Web Application (Django)

## Project Structure
```
practical_13/
├── README.md
├── requirements.txt
└── student_project/
    ├── manage.py
    ├── student_project/
    │   ├── __init__.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── students/
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── forms.py
        ├── models.py
        ├── tests.py
        ├── urls.py
        ├── views.py
        ├── migrations/
        │   └── __init__.py
        └── templates/
            └── students/
                ├── base.html
                ├── student_list.html
                ├── student_add.html
                ├── student_update.html
                ├── student_detail.html
                └── student_search.html
```

## Setup & Run Instructions
```bash
pip install -r requirements.txt
cd student_project
python manage.py makemigrations
python manage.py migrate
python manage.py test
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.
