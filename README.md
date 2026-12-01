# Maker Blog (Django + admin)

A small blog with two sample posts and comments. It also has a **demo login for the admin**, shown at the
bottom of the home page and kept in `blog/demo.py`.

- **On desktop:** `pip install -r requirements.txt`, `python manage.py migrate`, `python manage.py runserver`.

**The demo login is public on purpose.** It isn't a superuser: it can add and edit posts and view comments. It
can't delete anything, manage users or change its password. Never reuse this login or `SECRET_KEY` in a real
project.

**Tests in Olive:** a **Django blog with the admin** (OLV-02.6). It covers logging in to the admin and saving
there, sessions shared by two workers, messages, a CSRF-protected `ModelForm`, `get_absolute_url()` redirects
under `/p/<id>/`, and CSS (including the admin's) served without `STATIC_ROOT` in the settings. Posts and
comments are saved in SQLite: they stay when the server stops and reset when the post is updated in Olive.
