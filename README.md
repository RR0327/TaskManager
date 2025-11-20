# Task Management System

A complete Task Management System built with Django. This application provides user authentication, task creation and management, filtering options, and search functionality, all within a clean and responsive user interface.

## Features

- User Registration, Login, and Logout
- Create, Read, Update, and Delete (CRUD) Tasks
- Task Filtering by Status, Priority, and Due Date
- Search Functionality for Tasks
- User-Specific Task Management
- Clean, Responsive, and Well-Organized UI
- Scalable Project Structure Following Django Best Practices

## Installation and Setup

Follow the steps below to set up the project on your local machine.

### 1. Create and Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux
```

### 2. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

### 6. Access the Application

Open your browser and visit:

```
http://127.0.0.1:8000/
```

## Usage

- Register a new account or log in with existing credentials
- Create tasks with title, description, status, priority, and due date
- Filter tasks based on different criteria
- Search tasks using keywords
- Edit or delete tasks as needed

## Project Structure Overview

- `taskmanager/` – Django project configuration and settings
- `tasks/` – Core application containing models, views, forms, templates, and logic
- `templates/` – HTML templates used throughout the application
- `static/` – CSS, JavaScript, and static assets

---

# Credits

Developed by **Md Rakibul Hassan**

CSE Undergraduate | Backend Developer | Robotics & IoT Enthusiast

[LinkedIn](https://www.linkedin.com/in/md-rakibul-hassan-507b00308)
[GitHub](https://github.com/RR0327)

---

# License

This project is open source and distributed under the MIT License.

---
