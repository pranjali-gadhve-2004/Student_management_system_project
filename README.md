# Student Management System (Django)

A beginner-friendly Student Management System built with **Python, Django, HTML, CSS, SQLite and MVT architecture**.

## Features
- Add, view, search, update and delete student records (full CRUD).
- Search by student ID or name.
- Validate student ID, age and marks.
- Confirm before deleting a student.
- Sort students by name or marks.
- Show average marks and the top-performing student.
- Store records in SQLite, so they remain after restarting the application.

## Project structure

```text
Student_Management_System_Django/
│ manage.py
│ requirements.txt
│ README.md
├── student_management/       # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── students/                 # Django app
    ├── migrations/
    ├── models.py             # Model: Student database table
    ├── views.py              # Views: application logic
    ├── urls.py
    ├── admin.py
    ├── forms.py
    └── templates/students/   # HTML templates
        ├── base.html
        ├── student_list.html
        ├── student_form.html
        └── student_confirm_delete.html
└── static/css/style.css      # Styling
```

## Run on Windows

1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal in the folder containing `manage.py`.
4. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

5. Install Django:

```bash
pip install -r requirements.txt
```

6. Create the database tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

7. Start the server:

```bash
python manage.py runserver
```

8. Open this address in your browser:

```text
http://127.0.0.1:8000/
```

## MVT architecture
- **Model:** `students/models.py` defines the Student table.
- **View:** `students/views.py` handles add, list, search, update, delete and dashboard calculations.
- **Template:** HTML files display the pages. CSS styles the interface.

The SQLite database file (`db.sqlite3`) is created automatically after migrations.
