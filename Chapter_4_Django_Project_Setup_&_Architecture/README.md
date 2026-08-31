# Chapter 4: Django Project Setup & Architecture

This README combines the main ideas from the five Chapter 4 DOCX files into one simple implementation guide.

Use it as a step-by-step checklist while you build the examples yourself.

---

## 1) What this chapter is about

This chapter teaches the basic Django workflow:

1. Install and understand Django.
2. Create a project and apps.
3. Connect URLs to views.
4. Create models and database tables.
5. Use the Django ORM to query data.
6. Register models in the admin.
7. Reuse HTML with template inheritance.

The main idea is:

1. `Model` handles data and database work.
2. `View` handles logic and response generation.
3. `Template` handles what the user sees.

---

## 2) Chapter 01: Django install and introduction

### What to learn

1. Django is a high-level Python web framework.
2. It follows the MVT pattern.
3. Django helps you build web apps faster by giving you tools for URLs, views, templates, forms, database access, and admin.

### Simple implementation steps

1. Check Python is installed.
2. Install Django with `pip install django`.
3. Verify the installation with `python -m django --version`.
4. Create a new project with `django-admin startproject <project_name>`.
5. Enter the project folder.
6. Run the development server with `python manage.py runserver`.
7. Open the browser at `http://127.0.0.1:8000/`.

### What the project folder contains

1. `manage.py`
2. Inner project folder with `settings.py`, `urls.py`, `asgi.py`, and `wsgi.py`

### Easy way to remember MVT

1. `Model` = data/database
2. `View` = request handling and logic
3. `Template` = HTML page shown to the user

---

## 3) Chapter 02: Django URL Dispatcher

### What to learn

1. `urls.py` connects a URL path to a view function.
2. You can route URLs at the project level.
3. You can also move app URLs into each app for better reuse.
4. `include()` lets the project file forward URL handling to an app.

### Simple implementation steps for a single app

1. Create an app with `python manage.py startapp <app_name>`.
2. Add the app name to `INSTALLED_APPS` in `settings.py`.
3. Open the project `urls.py`.
4. Import the app views.
5. Add a `path()` entry for the view.
6. Create the view function in `views.py`.
7. Run the server and visit the URL.

### Simple implementation steps for multiple apps

1. Create more than one app if needed.
2. Add all apps to `INSTALLED_APPS`.
3. Create view functions in each app.
4. Register each URL in the project `urls.py`, or better, create an `urls.py` inside each app.
5. Use `include('app_name.urls')` from the project `urls.py`.

### Recommended structure

1. Project `urls.py` should only route to app URL files.
2. Each app should own its own `urls.py`.
3. Each app should own its own `views.py`.

### Example flow

1. Browser requests `/cor/learndj/`
2. Project `urls.py` sends `cor/` to `course.urls`
3. App `urls.py` matches `learndj/`
4. App view returns `HttpResponse()`

### Minimal code shape

1. In app `views.py`

```python
from django.http import HttpResponse

def learn_django(request):
    return HttpResponse("Hello Django")
```

2. In app `urls.py`

```python
from django.urls import path
from . import views

urlpatterns = [
    path("learndj/", views.learn_django),
]
```

3. In project `urls.py`

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("cor/", include("course.urls")),
]
```

---

## 4) Chapter 03: Django ORM Query and Custom Admin

### What to learn

1. The Django ORM lets you work with database records using Python code.
2. `all()`, `filter()`, `exclude()`, `get()`, `values()`, `values_list()`, `count()`, `first()`, and `last()` are common query methods.
3. `filter()` keeps matching rows.
4. `exclude()` removes matching rows.
5. The admin can be customized with `list_display`, `search_fields`, `list_filter`, and `ordering`.

### Simple implementation steps

1. Create a model in `models.py`.
2. Run `python manage.py makemigrations`.
3. Run `python manage.py migrate`.
4. Open the Django shell with `python manage.py shell`.
5. Query your model with ORM methods.
6. Register the model in `admin.py`.
7. Create a superuser with `python manage.py createsuperuser`.
8. Open `/admin/` and test the model.

### Common query patterns

1. `Student.objects.all()` for all rows.
2. `Student.objects.filter(age__gt=30)` for rows matching a condition.
3. `Student.objects.exclude(city="Delhi")` for rows that do not match.
4. `Student.objects.values("name", "city")` for dictionary-style results.
5. `Student.objects.count()` for total rows.

### Useful lookup operators

1. `__gt` for greater than
2. `__lt` for less than
3. `__gte` for greater than or equal
4. `__lte` for less than or equal
5. `__startswith` for prefix matching
6. `__icontains` for case-insensitive contains

### Simple admin customization

1. Register your model with `admin.site.register()` or `@admin.register()`.
2. Set `list_display` to show useful columns.
3. Set `search_fields` to search by important fields.
4. Set `list_filter` to filter by category fields.
5. Set `ordering` to control default sorting.

### Example admin setup

```python
from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["name", "age", "city"]
    search_fields = ["name", "city"]
    list_filter = ["city", "age"]
    ordering = ["name"]
```

---

## 5) Chapter 04: Models and Database Tables

### What to learn

1. A Django model becomes a database table.
2. Model fields become table columns.
3. Migrations track changes to your models.
4. Django creates SQL and applies it to the database using migration commands.

### Simple implementation steps

1. Create or open the app you want to use.
2. Write your model class in `models.py`.
3. Add the app to `INSTALLED_APPS`.
4. Run `python manage.py makemigrations`.
5. Check the generated migration file inside `migrations/`.
6. Run `python manage.py migrate`.
7. Confirm the table is created in the database.

### Basic model example

```python
from django.db import models

class Student(models.Model):
    stuid = models.IntegerField()
    stuname = models.CharField(max_length=70)
    stuemail = models.EmailField(max_length=70)
    stupass = models.CharField(max_length=70)
```

### Common field options

1. `null=True` means the database can store `NULL`.
2. `blank=True` means the field can be empty in forms.
3. `default="value"` sets a default value.
4. `verbose_name="Student Name"` changes the human-readable label.
5. `db_column="student_name"` changes the database column name.
6. `primary_key=True` makes the field the primary key.
7. `unique=True` prevents duplicate values.

### Common field types

1. `IntegerField`
2. `BigIntegerField`
3. `AutoField`
4. `FloatField`
5. `CharField`
6. `TextField`
7. `BooleanField`
8. `EmailField`

### Useful migration commands

1. `python manage.py makemigrations`
2. `python manage.py migrate`
3. `python manage.py sqlmigrate <app_name> <migration_number>`
4. `python manage.py showmigrations`

### Typical workflow

1. Write or change the model.
2. Run `makemigrations`.
3. Review the migration file.
4. Run `migrate`.
5. Use the model in views, shell, or admin.

---

## 6) Chapter 05: Template Inheritance

### What to learn

1. Template inheritance lets you create one shared base template.
2. Child templates extend the base template.
3. Shared layout parts go in `base.html`.
4. Page-specific content goes inside blocks.

### Simple implementation steps

1. Create a shared base template, usually `base.html`.
2. Add block areas like `title` and `content`.
3. Create child templates for each page.
4. Put `{% extends 'base.html' %}` as the first template tag.
5. Override the blocks you need in each child template.
6. Render the child template from the view.

### Basic pattern

1. Base template:

```html
<html>
<head>
    <title>{% block title %}{% endblock %}</title>
</head>
<body>
    {% block content %}{% endblock %}
</body>
</html>
```

2. Child template:

```html
{% extends 'base.html' %}

{% block title %}Home{% endblock %}

{% block content %}
  <h1>Hello I am Home Page</h1>
{% endblock %}
```

### Important rules

1. `{% extends %}` must be the first template tag.
2. A block name should not be repeated in the same template.
3. You can use `{{ block.super }}` if you want to keep parent content and add more.
4. A base template can define multiple blocks.

### Recommended app structure

1. Keep shared templates in one app if possible.
2. Let other apps extend that shared base template.
3. Use app-specific template folders like `core/templates/core/` and `course/templates/course/`.

### Example flow

1. `core/views.py` renders `core/home.html`
2. `core/home.html` extends `core/base.html`
3. `course/views.py` renders `course/courseinfo.html`
4. `course/courseinfo.html` also extends `core/base.html`

---

## 7) Best order to implement the chapter

If you want to build the examples one by one, follow this order:

1. Install Django and create the project.
2. Create one app and connect one simple URL to one view.
3. Add a second app and move app URLs into app-level `urls.py`.
4. Create a model and run migrations.
5. Register the model in admin and test it.
6. Practice ORM queries in the shell.
7. Create `base.html` and child templates.

---

## 8) Small checklist for your own implementation

1. Django installed and version checked.
2. Project created with `startproject`.
3. App created with `startapp`.
4. App added to `INSTALLED_APPS`.
5. URLs connected correctly.
6. Views return a response or render a template.
7. Models migrated successfully.
8. Admin registration works.
9. Template inheritance works.

---

## 9) Simple folder map to remember

1. `project/settings.py` for installed apps and database settings.
2. `project/urls.py` for top-level routing.
3. `app/views.py` for logic and responses.
4. `app/urls.py` for app-specific routing.
5. `app/models.py` for database structure.
6. `app/admin.py` for admin registration.
7. `app/templates/app_name/` for HTML templates.

---

## 10) Final idea

If you remember only one thing from this chapter, remember this:

1. Define the data in `models.py`.
2. Create the response in `views.py`.
3. Connect the route in `urls.py`.
4. Present the page in `templates/`.
5. Register and manage data in the admin.

