# students_api

A small Django REST Framework project for practicing class-based `APIView` CRUD.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/students/` for the DRF Browsable API.

## Endpoints

- `GET /students/` lists students.
- `POST /students/` creates a student with `name`, `email`, and `age`.
- `GET /students/<id>/` retrieves one student.
- `PUT /students/<id>/` updates one student.
- `DELETE /students/<id>/` deletes one student.

The views intentionally use `APIView` directly. They do not use ViewSets, routers, mixins, or generic views, so the request handling and serializer steps remain visible while learning.