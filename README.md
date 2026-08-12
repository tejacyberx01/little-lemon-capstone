# Little Lemon Web Application

Back-End Developer Capstone project for the Coursera "Back-End Developer Capstone" course.
Built with Django + Django REST Framework, backed by MySQL.

## Features

- Django serves static HTML pages (home, about, menu, book a table) via server-rendered templates.
- REST API for menu items and table bookings (`LittleLemonAPI` app).
- User registration and token authentication via [Djoser](https://djoser.readthedocs.io/).
- MySQL database backend (via PyMySQL, configured through a `.env` file).
- Unit tests for models, HTML views, and API endpoints.

## Project layout

```
LittleLemon/          # Django project (settings, root urls)
restaurant/            # HTML app: Menu & Booking models, templates, views
LittleLemonAPI/         # REST API app: serializers, viewsets, API urls
static/css/style.css    # Site styling
requirements.txt
Readme.txt              # API paths for peer reviewers
.env.example             # Template for local environment variables
```

## Local setup

1. **Clone and enter the project**

   ```
   git clone <this-repo-url>
   cd little-lemon-capstone
   ```

2. **Create a virtual environment and install dependencies**

   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   pip install -r requirements.txt
   ```

3. **Set up MySQL**

   Create a database and user in MySQL (e.g. via MySQL Workbench or the mysql CLI):

   ```sql
   CREATE DATABASE littlelemon;
   ```

4. **Configure environment variables**

   Copy `.env.example` to `.env` and fill in your MySQL credentials:

   ```
   copy .env.example .env
   ```

   (If you don't have MySQL installed and just want to try the app quickly, `.env.example`
   also shows a SQLite fallback you can switch to for local testing.)

5. **Run migrations and create an admin user**

   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```
   python manage.py runserver
   ```

   Visit http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ to manage
   Menu items and Bookings.

7. **Run the tests**

   ```
   python manage.py test
   ```

## API overview

See `Readme.txt` for the full list of API paths, example auth flow, and notes for peer reviewers.
