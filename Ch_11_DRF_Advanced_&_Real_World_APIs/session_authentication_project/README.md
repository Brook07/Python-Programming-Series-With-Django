# DRF Session Authentication and Model Permissions

This project demonstrates session-based authentication in Django REST
Framework. It exposes a teacher CRUD API and uses `DjangoModelPermissions` to
control write operations with the permissions assigned to the logged-in user.

## Request Flow

```text
Django login session
        -> SessionAuthentication
        -> DjangoModelPermissions
        -> TeacherModelViewSet
        -> TeacherSerializer
        -> JSON response
```

The project uses a `Teacher` model with `name`, `subject`, and `city` fields.

## 1. Create the Model and Serializer

File: `api/models.py`

```python
class Teacher(models.Model):
    name = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
```

File: `api/serializers.py`

```python
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['id', 'name', 'subject', 'city']
```

The serializer converts `Teacher` objects to JSON and validates incoming data.

## 2. Configure Authentication and Permissions

File: `api/views.py`

```python
class TeacherModelViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
```

`SessionAuthentication` reads the authenticated user from Django's login
session. The active `DjangoModelPermissions` class then checks the user's model
permissions before allowing the request.

The default permission mapping is:

| Method | Required permission |
| --- | --- |
| `GET` | Authenticated user; no model permission by default |
| `POST` | `api.add_teacher` |
| `PUT` or `PATCH` | `api.change_teacher` |
| `DELETE` | `api.delete_teacher` |

An anonymous user is rejected. A logged-in user without the required model
permission receives `403 Forbidden` for the corresponding write operation.

## 3. Connect the ViewSet to URLs

File: `session_authentication_project/urls.py`

```python
router = DefaultRouter()
router.register('teacherapi', views.TeacherModelViewSet, basename='teacher')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls', namespace='rest_framework')),
]
```

The router creates these API endpoints:

| Method | URL | Action |
| --- | --- | --- |
| `GET` | `/teacherapi/` | List teachers |
| `POST` | `/teacherapi/` | Create a teacher |
| `GET` | `/teacherapi/<id>/` | Retrieve a teacher |
| `PUT` | `/teacherapi/<id>/` | Replace a teacher |
| `PATCH` | `/teacherapi/<id>/` | Update part of a teacher |
| `DELETE` | `/teacherapi/<id>/` | Delete a teacher |

The browsable API login and logout pages are available under `/auth/login/` and
`/auth/logout/`.

## 4. Install and Run

Run these commands from the directory containing `manage.py`:

```bash
cd session_authentication_project
python -m venv .venv
source .venv/bin/activate
python -m pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The server runs at:

```text
http://127.0.0.1:8000/
```

Open the browsable API at
`http://127.0.0.1:8000/teacherapi/`, then use the **Log in** link to create a
session. The superuser can access all model operations.

## 5. Test the API

Request without a session:

```bash
curl -i http://127.0.0.1:8000/teacherapi/
```

Expected result: `403 Forbidden` because `SessionAuthentication` does not find
an authenticated user.

Example teacher JSON:

```json
{
    "name": "Asha Sharma",
    "subject": "Python",
    "city": "Delhi"
}
```

For browser-based testing, log in at `/auth/login/`, then use the browsable API
to send `GET`, `POST`, `PUT`, `PATCH`, and `DELETE` requests.

## 6. Session Authentication and CSRF

Session authentication uses a cookie, so it is convenient for browser clients.
For unsafe methods such as `POST`, `PUT`, `PATCH`, and `DELETE`, Django also
checks a CSRF token. The browsable API supplies the token automatically.

A non-browser client must preserve the session cookie and send a valid CSRF
token with write requests. Do not disable CSRF protection just to make a client
request work.

## 7. Permission Variations

The project keeps several permission classes commented in `api/views.py` for
comparison:

```python
permission_classes = [IsAuthenticated]
permission_classes = [AllowAny]
permission_classes = [IsAdminUser]
permission_classes = [IsAuthenticatedOrReadOnly]
permission_classes = [DjangoModelPermissions]
permission_classes = [DjangoModelPermissionsOrAnonReadOnly]
```

Enable one class at a time and restart the development server to compare how
authentication and authorization change. The active configuration is
`DjangoModelPermissions`.

Session authentication is appropriate for same-site browser applications. For
separate clients or public APIs, evaluate a token-based authentication scheme
and keep HTTPS enabled in production.
