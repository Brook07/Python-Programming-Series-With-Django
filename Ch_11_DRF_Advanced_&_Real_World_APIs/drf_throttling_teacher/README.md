# DRF Throttling — Teacher API

This project contains two small Django REST Framework projects that demonstrate
how throttling limits API requests. Both projects manage teacher records, but
they apply limits at different levels.

## Request Flow

```text
HTTP request
     -> authentication and permission checks
     -> throttle classes
     -> Teacher view
     -> TeacherSerializer
     -> JSON response or 429 Too Many Requests
```

The two examples are independent Django projects:

| Project | Main concept | API style |
| --- | --- | --- |
| `teacherapi_anon_user` | `AnonRateThrottle` and `UserRateThrottle` | `ModelViewSet` and router |
| `teacherapi_scoped` | `ScopedRateThrottle` | Explicit generic views and URLs |

The `Teacher` model contains `name`, `subject`, and `experience` fields.

## 1. Anonymous and Authenticated User Throttling

Project directory: `drf_throttling/teacherapi_anon_user`

### How it works

The active view is `TeacherModelViewSet` in `api/views.py`:

```python
class TeacherModelViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    throttle_classes = [AnonRateThrottle, UserRateThrottle]
```

The permission rule allows anonymous users to read, while only authenticated
users can create, update, or delete teachers.

The throttle rates are configured in `teacherapi_anon_user/settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_RATES': {
        'anon': '3/day',
        'user': '5/hour',
    }
}
```

- `AnonRateThrottle` identifies anonymous clients by IP address.
- `UserRateThrottle` identifies authenticated clients by user ID.
- When a limit is exceeded, DRF returns `429 Too Many Requests`.

### Endpoints

| Method | URL | Action |
| --- | --- | --- |
| `GET` | `/teacherapi/teachers/` | List teachers |
| `POST` | `/teacherapi/teachers/` | Create a teacher |
| `GET` | `/teacherapi/teachers/<id>/` | Retrieve a teacher |
| `PUT` | `/teacherapi/teachers/<id>/` | Replace a teacher |
| `PATCH` | `/teacherapi/teachers/<id>/` | Update part of a teacher |
| `DELETE` | `/teacherapi/teachers/<id>/` | Delete a teacher |

## 2. Scoped Throttling

Project directory: `drf_throttling/teacherapi_scoped`

`ScopedRateThrottle` lets each group of views use a different rate. The views
set `throttle_scope`, and the matching rates are configured in
`teacherapi_scoped/settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_RATES': {
        'view_teacher': '5/hour',
        'modify_teacher': '2/day',
    }
}
```

The read views use `view_teacher`, while create, update, and delete use
`modify_teacher`.

### Endpoints

| Method | URL | Scope | Limit |
| --- | --- | --- | --- |
| `GET` | `/teacherapi/teachers/` | `view_teacher` | 5/hour |
| `GET` | `/teacherapi/teachers/<id>/` | `view_teacher` | 5/hour |
| `POST` | `/teacherapi/teachers/create/` | `modify_teacher` | 2/day |
| `PUT` or `PATCH` | `/teacherapi/teachers/<id>/update/` | `modify_teacher` | 2/day |
| `DELETE` | `/teacherapi/teachers/<id>/delete/` | `modify_teacher` | 2/day |

This approach is useful when read operations should be relatively relaxed but
write operations need a stricter limit.

## 3. Install and Run

Run the commands for one project at a time.

### Run `teacherapi_anon_user`

```bash
cd drf_throttling/teacherapi_anon_user
python -m venv .venv
source .venv/bin/activate
python -m pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Run `teacherapi_scoped`

Open a separate terminal, or stop the first server before running:

```bash
cd drf_throttling/teacherapi_scoped
python -m venv .venv
source .venv/bin/activate
python -m pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Both servers use:

```text
http://127.0.0.1:8000/
```

## 4. Test the API

The anonymous project can be read without logging in:

```bash
curl -i http://127.0.0.1:8000/teacherapi/teachers/
```

Create a teacher after logging in through the browsable API or Django admin:

```json
{
    "name": "Asha Sharma",
    "subject": "Python",
    "experience": 5
}
```

For the scoped project, read requests use the `view_teacher` bucket:

```bash
curl -i http://127.0.0.1:8000/teacherapi/teachers/
curl -i http://127.0.0.1:8000/teacherapi/teachers/1/
```

Repeat requests until the configured limit is reached. The next request in the
same throttle window should return `429 Too Many Requests`.

## Key Concepts

| Throttle class | Identity used | Best for |
| --- | --- | --- |
| `AnonRateThrottle` | Client IP address | Limiting anonymous visitors |
| `UserRateThrottle` | Authenticated user ID | Limiting logged-in users globally |
| `ScopedRateThrottle` | Scope plus user or IP | Different limits for endpoint groups |

Throttle windows are controlled by the configured period, such as `hour` or
`day`. These examples use SQLite and development settings, so they are intended
for learning rather than production deployment.
