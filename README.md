# Django Login System

A Django web application implementing user registration, login, logout, and SQLite-based authentication.

## Features

* User registration
* User login
* User logout
* Session-based authentication
* Protected dashboard
* CSRF protection
* SQLite database

## Technologies

* Python
* Django
* SQLite
* HTML
* Git/GitHub

## How to Run

Clone the repository:

```bash
git clone https://github.com/isirapiumath/django-login-system.git
cd django-login-system
```

Install Django:

```bash
pip install django
```

Apply database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## Project Structure

```text
loginproject/
├── accounts/
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── loginproject/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py
└── db.sqlite3
```

## What I Learned

This project helped me learn Django URL routing, templates, HTML forms, user authentication, sessions, CSRF protection, database interaction using Django ORM, and Git/GitHub.
