# notes_api

A small Django REST Framework project for learning `ViewSet`, `ModelViewSet`,
and routers.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/notes/` for the `ModelViewSet` API.

## Endpoints

The router creates the following endpoints for `ModelViewSet`:

- `GET /notes/` lists notes.
- `POST /notes/` creates a note with `title` and `content`.
- `GET /notes/<id>/` retrieves one note.
- `PUT /notes/<id>/` replaces one note.
- `PATCH /notes/<id>/` partially updates one note.
- `DELETE /notes/<id>/` deletes one note.

The manual `ViewSet` exposes the same operations under `/notes-viewset/`:

- `GET /notes-viewset/` calls `list()`.
- `POST /notes-viewset/` calls `create()`.
- `GET /notes-viewset/<id>/` calls `retrieve()`.
- `PUT /notes-viewset/<id>/` calls `update()`.
- `PATCH /notes-viewset/<id>/` calls `partial_update()`.
- `DELETE /notes-viewset/<id>/` calls `destroy()`.

## Concepts

- A **ViewSet** groups related API actions in one class, but the developer must
	implement those actions manually.
- A **ModelViewSet** supplies the standard CRUD actions: list, create, retrieve,
	update, partial update, and destroy.
- A **Router** reads ViewSet action names and generates URL patterns and HTTP
	method mappings automatically.

## Comparison

| Approach | Amount of code | Abstraction | When to use |
| --- | --- | --- | --- |
| Function-based views | Most | Lowest | Learning HTTP flow or needing complete control |
| `APIView` | High | Low | Custom class-based request handling |
| `GenericAPIView` + mixins | Medium | Medium | Reusing CRUD behavior while controlling the view structure |
| `ViewSet` | Medium | Medium-high | Grouping related actions and controlling each action manually |
| `ModelViewSet` | Least | Highest | Standard model CRUD with minimal code |

The `ViewSet` implementation is useful for learning because it shows what each
CRUD action does. `ModelViewSet` removes that repeated code by reusing DRF's
standard implementations. The router removes repeated URL configuration for
both approaches.