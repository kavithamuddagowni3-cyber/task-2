# Social Media Django Project

This is a Django-based social media application. It includes both traditional server-side rendered web views and a RESTful API for social media features.

## Features

*   **Web Interface**: Uses standard Django templates, forms, and views.
*   **REST API**: Includes API endpoints (`api_views.py`, `api_urls.py`) and serializers for interacting with the application programmatically (likely using Django REST Framework).
*   **SQLite Database**: Uses a local SQLite database (`db.sqlite3`) for easy development and testing.

## Prerequisites

*   Python 3.x
*   Django
*   Django REST Framework (if utilizing the API endpoints)

## Installation & Running the Project

1. **Navigate to the project directory**:
   Ensure you are in the `task 2` directory containing `manage.py`.
   ```bash
   cd "C:\Users\mudda\Downloads\task 2"
   ```

2. **(Optional) Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install required packages** (Assuming standard dependencies):
   ```bash
   pip install django djangorestframework
   ```

4. **Apply database migrations**:
   The project includes a pre-existing `db.sqlite3` file, but if you need to set up the database from scratch:
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the application**:
   Open your web browser and navigate to `http://127.0.0.1:8000/`.

## Project Structure

*   `manage.py`: Django's command-line utility for administrative tasks.
*   `socialmedia/`: The main Django project configuration folder (settings, main URLs).
*   `social/`: The main application folder containing the logic, models, API views, serializers, templates, and static files for the social media features.
