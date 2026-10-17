# drf_auth_permission

Django REST Framework - Basic Authentication and Permission Classes.

- Project: `drf_auth_permission`
- App: `studentapi` (Student model: name, roll, city)
- Endpoint: `/studentapi/` (router-registered `StudentModelViewSet`)

## Run
    pip install django djangorestframework
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Authentication: `BasicAuthentication`. Permission in `views.py`: `IsAdminUser`
(switch the commented `permission_classes` lines to try `IsAuthenticated` / `AllowAny`).
