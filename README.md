# Django Blog CMS

Django blog with categories, comments and an admin panel. Only published posts are shown to visitors.

## Features
- Posts with categories and automatic slugs
- Visitors can leave comments on a post
- Draft and published states, managed in the Django admin
- Category filter pages

## How to use
These are the app files. Drop them into a Django project (tested with Django 6.1 on Python 3.13):

~~~
django-admin startproject mysite && cd mysite
python manage.py startapp blog
# copy models.py, views.py, urls.py, admin.py and the templates/ folder from this repo into blog/
~~~

In mysite/settings.py add "blog" to INSTALLED_APPS. In mysite/urls.py add:

~~~
path("blog/", include("blog.urls")),
~~~

~~~
python manage.py makemigrations blog
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
~~~

Open http://127.0.0.1:8000/blog/ and add data in the admin at http://127.0.0.1:8000/admin/.
