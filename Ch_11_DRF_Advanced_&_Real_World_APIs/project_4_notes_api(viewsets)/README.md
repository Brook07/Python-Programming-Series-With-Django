# notes_api

A small Django REST Framework project for learning ViewSets and Routers.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/notes/` for the DRF Browsable API.

## Endpoints

The router automatically creates these endpoints:

- `GET /notes/` lists notes.
- `POST /notes/` creates a note with `title` and `content`.
- `GET /notes/<id>/` retrieves one note.
- `PUT /notes/<id>/` replaces one note.
- `PATCH /notes/<id>/` partially updates one note.
- `DELETE /notes/<id>/` deletes one note.

## Concepts

- A **ViewSet** groups related API actions in one class.
- `ModelViewSet` supplies the standard CRUD actions: list, create, retrieve, update, partial update, and destroy.
- A **Router** reads the ViewSet actions and generates the URL patterns and HTTP method mappings automatically.

Compared with `APIView`, a ViewSet keeps related actions together and needs less URL wiring. Compared with the earlier GenericAPIView plus mixins approach, `ModelViewSet` combines the common mixins and lets a Router generate the routes, so this version has the least repeated code.