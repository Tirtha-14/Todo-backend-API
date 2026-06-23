# Todo Backend API

## Project Overview

This is a Todo Management REST API developed using Flask and SQLite. The API allows users to create, view, update, delete, and manage todos efficiently.

## Technologies Used

* Python
* Flask
* SQLite
* Postman (for API testing)

## Database Structure

Table Name: `todos`

| Column      | Type                              |
| ----------- | --------------------------------- |
| id          | INTEGER PRIMARY KEY AUTOINCREMENT |
| title       | TEXT                              |
| description | TEXT                              |
| priority    | TEXT                              |
| due_date    | TEXT                              |
| status      | TEXT                              |
| created_at  | TEXT                              |

## Features

* Create Todo
* View All Todos
* View Todo by ID
* Update Todo
* Delete Todo
* Mark Todo as In Progress
* Mark Todo as Completed
* Mark Todo as Not Started
* View Completed Todos
* View In Progress Todos
* View Not Started Todos
* View Todo Statistics
* Input Validation
* Proper Error Handling

## API Endpoints

### Create Todo

POST `/todos`

### Get All Todos

GET `/todos`

### Get Todo By ID

GET `/todos/<id>`

### Update Todo

PUT `/todos/<id>`

### Delete Todo

DELETE `/todos/<id>`

### Mark Todo In Progress

PATCH `/todos/<id>/start`

### Mark Todo Completed

PATCH `/todos/<id>/complete`

### Mark Todo Not Started

PATCH `/todos/<id>/incomplete`

### Get Completed Todos

GET `/todos/completed`

### Get In Progress Todos

GET `/todos/inprogress`

### Get Not Started Todos

GET `/todos/notstarted`

### Get Todo Statistics

GET `/todos/stats`

## How to Run

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Step 3: Install Flask

```bash
pip install flask
```

### Step 4: Create Database

```bash
python create_db.py
```

### Step 5: Run Application

```bash
python app.py
```

### Step 6: Test APIs

Use Postman to test all API endpoints.

## Testing

The application has been tested for:

* Successful requests
* Invalid requests
* Missing data
* Invalid IDs
* Status updates
* Database operations

## Author

Tirtha Mogarkar
Backend Development Internship Project
