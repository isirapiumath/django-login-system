# Django Login & Email Verification System

A Django web application featuring user registration, email-based authentication, email verification, login/logout, and a protected dashboard.

## Features

* User registration with email and password
* Email used as the username for Django's built-in authentication system
* Email verification before account activation
* Secure verification tokens using Django's built-in token generator
* Login and logout functionality
* Protected dashboard for authenticated users
* Invalid verification link handling
* Gmail SMTP integration for sending verification emails
* SQLite database for development
* Custom user interface

## Technologies

* **Python**
* **Django 6.1**
* **SQLite**
* **HTML / CSS**
* **Gmail SMTP**
* **Django Authentication System**

## Project Structure

```text
loginproject/
├── accounts/
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── verification_failed.html
│   │       └── ...
│   ├── urls.py
│   └── views.py
│
├── loginproject/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/isirapiumath/django-login-system 
cd loginproject
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Email Configuration

The application uses Gmail SMTP to send account verification emails.

In `settings.py`, configure the Django mailer:

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "smtp.gmail.com",
            "port": 587,
            "username": "your-email@gmail.com",
            "password": "your-app-password",
            "use_tls": True,
        },
    },
}
```

Replace the placeholder values with your own Gmail address and Google App Password.

**Do not upload your real Gmail App Password to GitHub.**

For a production project, use environment variables or another secure secrets-management method instead of storing credentials directly in `settings.py`.

## Authentication Flow

```text
User Registration
       ↓
Account Created
       ↓
Account Deactivated
(is_active = False)
       ↓
Verification Token Generated
       ↓
Verification Email Sent
       ↓
User Clicks Verification Link
       ↓
Token Validated
       ↓
Account Activated
(is_active = True)
       ↓
User Can Login
       ↓
Dashboard
```

## Important Notes

This project currently uses Django's default `User` model and stores the user's email as the username.

The SQLite database is intended for development and is not included in the repository.

## Future Improvements

* Better duplicate-email error handling
* Password reset functionality
* Improved form validation
* Environment-variable based email configuration
* User profile system
* LMS-specific features
* Production database support
* Deployment configuration

## License

This project is for educational and development purposes.
