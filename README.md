# Django REST Framework - Job Applicant Validation System

## Overview

This project is a back-end application built with **Django** and **Django REST Framework (DRF)** designed to manage job applicants and process their applications with robust, custom serializer-level validation rules. It ensures data integrity by enforcing specific formatting, business logic, and file upload requirements for incoming candidate profiles.

---

## Features & Custom Validations

The application implements rigorous data validation in `ApplicantSerializers`:

1. **Full Name Validation (`validate_full_name`):** Ensures that the applicant's name does not contain any numeric digits.
2. **Email Uniqueness (`validate_email`):** Checks if the provided email address is already registered in the database to prevent duplicate submissions.
3. **Age Restriction (`validate_age`):** Enforces a minimum age requirement of 18 years for applicants.
4. **Phone Number Format (`validate_phone`):** Validates that phone numbers adhere to the Uzbek international format, starting with `+998`.
5. **GitHub Link Verification (`validate_github`):** Ensures that the provided GitHub profile link starts with `github.com`.
6. **CV / Resume File Upload:** Supports uploading candidate resume documents into dedicated storage (`resumes/` folder).

---

## Tech Stack

- **Python 3.x**
- **Django**
- **Django REST Framework (DRF)**
- **SQLite** (Default development database)

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET** | `/api/applications/` | Retrieve a list of all applicant submissions. |
| **POST** | `/api/applications/create/` | Submit a new job application with validation and CV upload. |
| **GET** | `/api/applications/<int:pk>/` | Retrieve detailed information for a specific applicant. |
| **PUT** | `/api/applications/<int:pk>/update/` | Update an existing applicant's record. |
| **DELETE** | `/api/applications/<int:pk>/delete/` | Remove an applicant's record from the database. |

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ismoilov-dev/Validation.git
   cd Validation
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django djangorestframework
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

---

## Author

**Ismoilov**  
GitHub: [ismoilov-dev](https://github.com/ismoilov-dev)
