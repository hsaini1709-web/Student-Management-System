# Student Management System

## Project Overview
The Student Management System is a Python-based application developed using FastAPI and MySQL. It provides REST APIs to manage student records and their related activities.

## Technologies Used
- Python
- FastAPI
- MySQL
- Pydantic
- REST API
- Git and GitHub

## Features

### Student Management
- Add new students
- View all students
- View student by ID
- Search students by keyword
- Update student details
- Soft delete students
- Restore inactive students
- Permanently delete students

### Activity Management
- Add activities for students
- View activity records
- Update activity details
- Delete activities
- Validate student references

## Database Structure

### Students Table
- student_id (Primary Key)
- full_name
- age
- email (Unique)
- status

### Activities Table
- activity_id (Primary Key)
- student_id (Foreign Key)
- activity_name
- description
- activity_date

## API Endpoints

### Student APIs
| Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Add student |
| GET | `/students/` | View all students |
| GET | `/students/{student_id}` | View student by ID |
| GET | `/students/search/` | Search students |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Soft delete student |
| PUT | `/students/{student_id}/restore` | Restore student |
| DELETE | `/students/{student_id}/permanent` | Permanently delete student |

### Activity APIs
| Method | Endpoint | Description |
|---|---|---|
| POST | `/activities/` | Add activity |
| GET | `/activities/` | View activities |
| GET | `/activities/{activity_id}` | View activity by ID |
| PUT | `/activities/{activity_id}` | Update activity |
| DELETE | `/activities/{activity_id}` | Delete activity |

## Installation and Setup

1. Clone the repository:
   `git clone https://github.com/hsaini1709-web/Student-Management-System.git`

2. Open the project folder.

3. Install required packages:
   `py -m pip install fastapi uvicorn mysql-connector-python python-dotenv`

4. Create a `.env` file and configure your MySQL database credentials.

5. Create the database and required tables in MySQL.

6. Run the application:
   `py -m uvicorn api:app --reload`

7. Open Swagger documentation:
   `http://127.0.0.1:8000/docs`

## Project Status
Core Student and Activity APIs have been implemented and tested.

## Author
Student Management System Project
