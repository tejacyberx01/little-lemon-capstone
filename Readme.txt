Little Lemon Web Application - Back-End Developer Capstone
=============================================================

API paths for peer reviewers to test (use Insomnia or similar REST client):

/api/menu-items/
/api/menu-items/<id>/
/api/bookings/
/api/bookings/<id>/
/auth/users/            (POST - register a new user)
/auth/token/login/      (POST - obtain auth token)
/auth/token/logout/     (POST - invalidate auth token, requires token)
/auth/users/me/         (GET - view current logged-in user, requires token)

HTML pages (Django templates, no separate frontend framework):

/            Home page
/about/      About page
/menu/       Full menu listing
/menu/<id>/  Single menu item detail
/book/       Table booking form + list of bookings

Notes for reviewers
--------------------
- GET requests on /api/menu-items/ and /api/bookings/ work without authentication.
- POST / PUT / PATCH / DELETE on those two endpoints require an auth token.
  1. Register: POST /auth/users/  with body  username, password
  2. Login:    POST /auth/token/login/  with body  username, password
     -> returns {"auth_token": "..."}
  3. Send the token on subsequent requests as a header:
     Authorization: Token <auth_token>
- The Django admin site is available at /admin/ (create a superuser with
  `python manage.py createsuperuser`) to add/edit Menu items and Bookings.
- See README.md in this repository for full local setup instructions
  (virtual environment, MySQL configuration, running migrations, and
  running the test suite).
