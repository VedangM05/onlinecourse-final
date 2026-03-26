# Online Course App - Final Project

This is a Django-based Online Course application built for the IBM Full Stack Developer Professional Certificate.

## Features
- Course and Lesson Management
- Assessment System with Questions and Choices
- Exam Submission and Result Evaluation
- Django Admin Integration
- Bootstrap-based Responsive UI

## Setup Instructions
1. Create a virtual environment: `python3 -m venv venv`
2. Activate it: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Start server: `python manage.py runserver`

## Tasks Completed
- **Task 1**: Implemented `Question`, `Choice`, and `Submission` models in `models.py`.
- **Task 2**: Configured `admin.py` with Inlines and Admin classes.
- **Task 3**: Generated `03-admin-site` screenshot.
- **Task 4**: Created `course_details_bootstrap.html` template.
- **Task 5**: Implemented `submit` and `show_exam_result` in `views.py`.
- **Task 6**: Configured `urls.py` with submission routes.
- **Task 7**: Generated `07-final` screenshot of exam success.
