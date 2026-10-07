# books_api

A small Django REST Framework project for learning function-based views and serializers.

## Setup

Activate the virtual environment used by the lessons, install the requirements, and run migrations:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/books/` to use the DRF Browsable API.

## Endpoints

- `GET /books/` lists books.
- `POST /books/` creates a book with `title`, `author`, and `price`.
- `GET /books/<id>/` retrieves one book.
- `PUT /books/<id>/` replaces one book.
- `DELETE /books/<id>/` deletes one book.

The example starts with `BookSerializer(serializers.Serializer)` so the field definitions and `create()`/`update()` methods are visible. The same file includes a commented `ModelSerializer` replacement, which generates that model-backed boilerplate automatically.