#  Task Manager API

A production-ready RESTful Task Management API built with Django and Django REST Framework.  
This project implements secure JWT authentication, user-specific task isolation, filtering, pagination, Swagger documentation, and automated unit testing.

---

##  Project Overview

This API allows users to:

- Register and authenticate using JWT
- Create, retrieve, update, and delete tasks
- Filter tasks by completion status
- Access interactive API documentation via Swagger
- Run automated unit tests

The project follows REST principles and enforces proper authentication and authorization.

---

## 🛠 Tech Stack

- Python 3.12
- Django 6.x
- Django REST Framework
- Simple JWT (JWT Authentication)
- django-filter (Filtering Support)
- drf-yasg (Swagger Documentation)
- SQLite (default database)

---

##  Authentication Flow

This API uses JWT (JSON Web Tokens).

### 1️⃣ Register User
POST /api/register/

### 2️⃣ Obtain Access Token
POST /api/token/

### 3️⃣ Authorize in Swagger
Click  **Authorize** and enter:

Bearer <access_token>

All protected endpoints require this token.

---

##  API Endpoints

### 🔹 Authentication

| Method | Endpoint | Description |
|--------|----------|------------|
| POST | `/api/register/` | Register new user |
| POST | `/api/token/` | Obtain access & refresh token |
| POST | `/api/token/refresh/` | Refresh access token |

---

### 🔹 Task Management

| Method | Endpoint | Description |
|--------|----------|------------|
| GET | `/api/tasks/` | List user tasks |
| POST | `/api/tasks/` | Create new task |
| GET | `/api/tasks/{id}/` | Retrieve specific task |
| PUT | `/api/tasks/{id}/` | Update entire task |
| PATCH | `/api/tasks/{id}/` | Partial update |
| DELETE | `/api/tasks/{id}/` | Delete task |

---

##  Filtering & Pagination

### Filter by completion status:
GET /api/tasks/?completed=true

### Pagination:
Default page size: 5

GET /api/tasks/?page=2

---

##  API Documentation

Swagger UI:
http://127.0.0.1:8000/swagger/

ReDoc:
http://127.0.0.1:8000/redoc/

---

## ⚙️ Local Setup Instructions

###  Clone Repository


git clone https://github.com/harshu1452/task-manager-api.git

cd task-manager-api


---

###  Create Virtual Environment

Windows:

python -m venv venv
venv\Scripts\activate


Mac/Linux:

python -m venv venv
source venv/bin/activate


---

###  Install Dependencies


pip install -r requirements.txt


---

###  Apply Migrations


python manage.py migrate


---

### 5️ Run Server


python manage.py runserver


Server runs at:
http://127.0.0.1:8000/

---

##  Running Tests

This project includes automated unit tests.

Run:

python manage.py test


Expected result:

Ran X tests
OK


---

## Permissions

- Users can only access their own tasks.
- Admin users can view all tasks.
- All task endpoints require authentication.

---

##  Project Structure


task-manager-api/
│
├── accounts/ # User registration
├── tasks/ # Task CRUD logic
├── task_manager/ # Project configuration
├── manage.py
├── requirements.txt
└── README.md


---

##  Design Decisions

- JWT chosen for stateless authentication.
- DRF generics used for clean and scalable CRUD implementation.
- Filtering implemented using django-filter.
- Swagger integrated for interactive API exploration.
- Pagination enabled to support scalable data handling.
- Tests written to ensure endpoint correctness and permission enforcement.

---

## 👨 Author

Harsh Koli  
Backend Developer