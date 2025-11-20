# Task Management System

A fully functional Task Management System built with Django, featuring user authentication, task CRUD operations, filtering, and search functionality.

## Features

- User Registration, Login, and Logout
- Create, Read, Update, Delete Tasks
- Task Filtering (Status, Priority, Due Date)
- Task Search
- User-specific Data
- Responsive Design
- Professional UI

## Setup Instructions

1. Create virtual environment:

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

Install dependencies:

bash
pip install -r requirements.txt
Run migrations:

bash
python manage.py makemigrations
python manage.py migrate
Create superuser (optional):

bash
python manage.py createsuperuser
Run development server:

bash
python manage.py runserver
Visit http://127.0.0.1:8000/

Usage
Register a new account or login

Create tasks with title, description, status, priority, and due date

Use filters to organize your tasks

Search through your tasks

Update or delete tasks as needed

text

## Step 7: Run Migrations and Start Server

```bash
# Make sure you're in the directory with manage.py
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run the development server
python manage.py runserver
Step 8: Access the Application
Open your browser and go to http://127.0.0.1:8000/

Register a new account

Start creating and managing your tasks!
```
