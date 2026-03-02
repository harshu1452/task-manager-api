# Task Manager API

## Features
- JWT Authentication
- User Registration
- CRUD Operations
- Pagination
- Filtering by completed
- Swagger Documentation
- Unit Tests

## Setup

1. Clone repo
2. Create virtual environment
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py runserver

## API Docs
- Swagger: /swagger/
- ReDoc: /redoc/

## Auth
- Register: POST /api/register/
- Login: POST /api/token/

## Run Tests
python manage.py test