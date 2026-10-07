# Student Serialization API

## In Simple Words

This project reads student information from the database and sends it to a browser or another application as JSON.

```text
Database -> Student model -> StudentSerializer -> JSON response
```

For example, a student stored in the database can be returned like this:

```json
{
  "id": 1,
  "name": "Alex",
  "roll": 1,
  "city": "London"
}
```

The available URLs are:

- `GET /stuinfo/` - returns all students.
- `GET /stuinfo/1` - returns the student whose ID is `1`.

This project is a student data viewer API. It reads existing records; it does not create students through an API endpoint.

This project is a small Django REST Framework learning project. It demonstrates how Django model objects are serialized into JSON and returned from HTTP endpoints.

## What the project contains

- A `Student` model with `name`, `roll`, and `city` fields.
- A `StudentSerializer` based on `ModelSerializer`.
- A list endpoint that returns all students.
- A detail endpoint that returns one student by primary key.
- An SQLite database stored in `db.sqlite3`.

## Project structure

```text
gs1/
├── manage.py
├── db.sqlite3
├── myapp.py                 # Small requests-based API client
├── api/
│   ├── models.py            # Student database model
│   ├── serializers.py       # StudentSerializer
│   ├── views.py             # List and detail views
│   └── migrations/           # Database migrations
└── gs1/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## How the request works

```text
HTTP request
    |
    v
gs1/urls.py
    |
    v
api/views.py
    |
    v
Student model -> StudentSerializer -> JSON response
```

`StudentSerializer` exposes these fields:

```json
{
  "id": 1,
  "name": "Alex",
  "roll": 1,
  "city": "London"
}
```

## Requirements

- Python 3
- Django
- Django REST Framework
- `requests` (only required to run `myapp.py`)

Install the dependencies from the project directory:

```bash
python -m pip install django djangorestframework requests
```

The project was created with Django 5.2.x. A compatible Django version should be used when reproducing the example.

## Setup and run

Open a terminal in this directory:

```bash
cd /home/utsav/Documents/Python-Programming-Series/Ch_11_DRF_Advanced_\&_Real_World_APIs/DRF_Code/DRF_Code/gs1
```

Apply the migrations and check the project:

```bash
python manage.py migrate
python manage.py check
```

Start Django's development server:

```bash
python manage.py runserver
```

The server is available at `http://127.0.0.1:8000/`.

## API endpoints

### List all students

```http
GET /stuinfo/
```

Example with `curl`:

```bash
curl http://127.0.0.1:8000/stuinfo/
```

The response is a JSON array:

```json
[
  {
    "id": 1,
    "name": "Alex",
    "roll": 1,
    "city": "London"
  }
]
```

### Get one student

```http
GET /stuinfo/<id>
```

Example:

```bash
curl http://127.0.0.1:8000/stuinfo/1
```

The detail view uses `JSONRenderer` and returns one student as a JSON object.

## Add sample data

Use Django's shell to create records:

```bash
python manage.py shell -c "from api.models import Student; Student.objects.create(name='Alex', roll=1, city='London')"
```

Then call the list or detail endpoint again.

## Optional Python client

`myapp.py` sends a request to `/stuinfo/1` and prints the decoded JSON response. Start the development server first, then run:

```bash
python myapp.py
```

Change the `URL` value in `myapp.py` when you want to request a different student.

## Useful commands

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py shell
python manage.py runserver
```

This is a development example. Before deploying a real API, configure a production secret key, `DEBUG = False`, allowed hosts, authentication, validation, and a production database.
