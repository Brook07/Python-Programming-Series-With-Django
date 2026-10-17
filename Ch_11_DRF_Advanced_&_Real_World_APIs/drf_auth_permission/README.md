# DRF Authentication and Permission Classes

This project demonstrates how Django REST Framework uses authentication and
permission classes to protect an API.

The API manages student records. A user must log in with Basic Authentication,
and the current permission rule allows only staff users to access the API.

## Request Flow

The code works in this order:

```text
Student model
                -> StudentSerializer
                -> StudentModelViewSet
                -> BasicAuthentication
                -> IsAdminUser permission
                -> URL route: /studentapi/
                -> JSON response
```

## 1. Create the Model

The model defines the database table and the fields stored for each student.

File: `studentapi/models.py`

```python
from django.db import models


class Student(models.Model):
        name = models.CharField(max_length=50)
        roll = models.IntegerField()
        city = models.CharField(max_length=50)
```

Django automatically adds an `id` field as the primary key.

## 2. Create the Serializer

The serializer converts `Student` objects into JSON and validates incoming
request data.

File: `studentapi/serializers.py`

```python
from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
        class Meta:
                model = Student
                fields = ['id', 'name', 'roll', 'city']
```

Example JSON object:

```json
{
        "id": 1,
        "name": "Asha",
        "roll": 101,
        "city": "Delhi"
}
```

## 3. Create the API View

The ViewSet provides the CRUD operations and protects them with authentication
and permission classes.

File: `studentapi/views.py`

```python
from rest_framework import viewsets
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAdminUser


class StudentModelViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer
        authentication_classes = [BasicAuthentication]
        permission_classes = [IsAdminUser]
```

### How authentication and permission work

1. `BasicAuthentication` reads the username and password from the request.
2. DRF authenticates the user and stores it in `request.user`.
3. `IsAdminUser` checks whether `request.user.is_staff` is `True`.
4. Only a staff user can continue to the ViewSet action.

The result is:

```text
No credentials             -> 401 Unauthorized
Valid non-staff user       -> 403 Forbidden
Valid staff user           -> Request is allowed
```

`ModelViewSet` automatically provides these actions:

| Method | URL | Action |
| --- | --- | --- |
| `GET` | `/studentapi/` | List students |
| `POST` | `/studentapi/` | Create a student |
| `GET` | `/studentapi/<id>/` | Retrieve one student |
| `PUT` | `/studentapi/<id>/` | Replace a student |
| `PATCH` | `/studentapi/<id>/` | Update part of a student |
| `DELETE` | `/studentapi/<id>/` | Delete a student |

## 4. Connect the View to a URL

The router connects the ViewSet to the `/studentapi/` endpoint.

File: `drf_auth_permission/urls.py`

```python
from rest_framework.routers import DefaultRouter
from studentapi import views


router = DefaultRouter()
router.register('studentapi', views.StudentModelViewSet, basename='student')

urlpatterns = [
        path('admin/', admin.site.urls),
        path('', include(router.urls)),
]
```

The router creates the list and detail URLs automatically, so separate URL
patterns are not needed for each CRUD operation.

## 5. Configure DRF

File: `drf_auth_permission/settings.py`

```python
REST_FRAMEWORK = {
        'DEFAULT_AUTHENTICATION_CLASSES': [
                'rest_framework.authentication.BasicAuthentication'
        ],
        'DEFAULT_PERMISSION_CLASSES': [
                'rest_framework.permissions.IsAuthenticated'
        ]
}
```

These are the project-wide defaults. The ViewSet explicitly uses
`IsAdminUser`, so the ViewSet rule is stricter than the global
`IsAuthenticated` rule.

## 6. Install and Run

Run these commands from the `drf_auth_permission` directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install django djangorestframework
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The server runs at:

```text
http://127.0.0.1:8000/
```

The `createsuperuser` account is a staff user and can access the protected API.

## 7. Create Demo Users in PowerShell

The project includes a local-only file named `.demo-credentials.ps1`. It stores
the demo credentials separately and creates or updates both users in the Django
database.

Run these commands in PowerShell from the project directory:

```powershell
python -m pip install django djangorestframework
python manage.py migrate
.\.demo-credentials.ps1
```

The script creates these accounts:

```text
Superuser: demo_admin / AdminDemo_2026!
Regular user: demo_user / UserDemo_2026!
```

The superuser can access the API. The regular user can authenticate, but the
current `IsAdminUser` permission returns `403 Forbidden` for that user.

The credentials file and `db.sqlite3` are ignored by Git because they are only
for this local demonstration. Do not use these example passwords in a real
application.

## 8. Test the API

### Request without login

```bash
curl -i http://127.0.0.1:8000/studentapi/
```

Expected result: `401 Unauthorized`.

### Request with the superuser

Replace the username and password with the values created by
`createsuperuser`:

```bash
curl -i -u YOUR_USERNAME:YOUR_PASSWORD \
        http://127.0.0.1:8000/studentapi/
```

Expected result: `200 OK` and a JSON list of students.

### Create a student

```bash
curl -i -u YOUR_USERNAME:YOUR_PASSWORD \
        -H "Content-Type: application/json" \
        -d '{"name":"Asha","roll":101,"city":"Delhi"}' \
        http://127.0.0.1:8000/studentapi/
```

Expected result: `201 Created`.

The same credentials can be used with `/studentapi/1/` for `GET`, `PUT`,
`PATCH`, and `DELETE`. Replace `1` with the student ID returned by the create
request.

## 9. Try Other Permission Classes

In `studentapi/views.py`, use one permission class at a time:

```python
permission_classes = [IsAuthenticated]  # Any logged-in user
permission_classes = [AllowAny]         # Anyone, including anonymous users
permission_classes = [IsAdminUser]       # Staff users only
```

Restart the server and repeat the API request after changing the class.

This shows that authentication identifies the user, while the permission class
decides whether that user is allowed to access the view.

`views_variants.py` contains earlier tutorial examples. It is for reference
only and is not connected to the active URL configuration.

## Important Note

`IsAdminUser` checks `user.is_staff`, not only whether the user has a password.
Therefore, a normal authenticated user receives `403 Forbidden`. A superuser
created with `createsuperuser` can access the API because Django marks it as a
staff user.

Basic Authentication is suitable for this learning demo. In a real application,
use HTTPS so credentials are not exposed during transport.
