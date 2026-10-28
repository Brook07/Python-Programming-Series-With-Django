# notes_api

A small Django REST Framework project for learning `ViewSet`, `ModelViewSet`,
and routers.

## Locate the Project

Project folder:

```text
Ch_10_Django_REST_Framework_(DRF)/project_4_notes_api(ModelViewSet)/
```

From the repository root, open a terminal and run:

```bash
cd 'Ch_10_Django_REST_Framework_(DRF)/project_4_notes_api(ModelViewSet)'
```

## Install and Run

Create and activate a virtual environment if you have not already created one:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open these URLs while the server is running:

- `http://127.0.0.1:8000/notes/` for the `ModelViewSet` browsable API.
- `http://127.0.0.1:8000/notes-viewset/` for the manually implemented `ViewSet`.

Press `Ctrl+C` in the server terminal to stop the server.

## Demo the API

Use a second terminal while the server is running.

### 1. List notes

```bash
curl http://127.0.0.1:8000/notes/
```

### 2. Create a note

```bash
curl -X POST http://127.0.0.1:8000/notes/ \
	-H 'Content-Type: application/json' \
	-d '{"title":"Learn DRF","content":"Practice serializers and routers."}'
```

Copy the `id` from the response and replace `1` in the next commands if needed.

### 3. Retrieve, update, and delete a note

```bash
curl http://127.0.0.1:8000/notes/1/

curl -X PATCH http://127.0.0.1:8000/notes/1/ \
	-H 'Content-Type: application/json' \
	-d '{"content":"Practice CRUD with ModelViewSet."}'

curl -X DELETE http://127.0.0.1:8000/notes/1/
```

Repeat the same requests with `/notes-viewset/1/` to demonstrate the manual
`ViewSet` implementation.

## What to Show in a Demo

1. Open `/notes/` in a browser and create a note through the browsable API.
2. Show that the new note appears in the list response.
3. Use `PATCH` to change the content and `DELETE` to remove it.
4. Open `/notes-viewset/` and explain that the same CRUD actions are written
   manually in `notes/views.py`.
5. Explain that the router creates the URL patterns automatically.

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

## Run Tests

```bash
python manage.py test
python manage.py check
```