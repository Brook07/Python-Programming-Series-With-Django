# Student Deserialization API

This project demonstrates the deserialization side of Django REST Framework. It accepts a JSON request, converts the request bytes into Python data, validates that data with a serializer, and saves a valid `Student` object to an SQLite database.

## Request flow

```text
POST /stucreate/
    |
    v
request.body (JSON bytes)
    |
    v
JSONParser().parse(...)
    |
    v
StudentSerializer(data=pythondata)
    |
    +--> invalid data: return serializer.errors
    |
    +--> valid data: serializer.save()
                 |
                 v
            Student.objects.create(...)
```

The project uses a plain `serializers.Serializer`, rather than a `ModelSerializer`, so its `create()` method explicitly calls `Student.objects.create()`.

## Project structure

```text
DRF_Code/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── myapp.py                 # Example requests client
├── api/
│   ├── models.py            # Student model
│   ├── serializers.py       # Validation and create() logic
│   ├── views.py              # POST endpoint
│   ├── admin.py              # Student admin registration
│   └── migrations/           # Database migrations
└── gs2/
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## Requirements

- Python 3
- Django, as constrained in `requirements.txt`
- Django REST Framework
- `requests` for the optional `myapp.py` client

Install the project dependencies from this directory:

```bash
python -m pip install -r requirements.txt
```

## Setup and run

Open a terminal in the project directory:

```bash
cd /home/utsav/Documents/Python-Programming-Series/Ch_11_DRF_Advanced_\&_Real_World_APIs/DRF_Code_Deserialization/DRF_Code
```

Apply the database migrations and check the Django configuration:

```bash
python manage.py migrate
python manage.py check
```

Start the development server:

```bash
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/`.

## API endpoint

### Create a student

```http
POST /stucreate/
Content-Type: application/json
```

Request body:

```json
{
  "name": "Ronil",
  "roll": 301,
  "city": "Banepa"
}
```

Using `curl`:

```bash
curl -X POST http://127.0.0.1:8000/stucreate/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Ronil","roll":301,"city":"Banepa"}'
```

For valid data, the endpoint creates a database record and returns:

```json
{
  "msg": "Data Created"
}
```

The serializer validates all three fields:

- `name`: string, maximum 100 characters
- `roll`: integer
- `city`: string, maximum 100 characters

Invalid data is not saved. The response contains the serializer validation errors as JSON. The view is currently implemented for `POST`; other methods return a plain-text instruction to send a POST request.

## Test with the included client

With the development server running, open a second terminal in the project directory and run:

```bash
python myapp.py
```

The client posts the sample record to `http://127.0.0.1:8000/stucreate/` and prints the JSON response.

## Django admin

The `Student` model is registered in the admin site. Create an administrator account with:

```bash
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/` while the server is running.

## Useful commands

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py shell
python manage.py createsuperuser
python manage.py runserver
```

This is a learning project. Production deployments should use a secure secret key, `DEBUG = False`, configured allowed hosts, authentication, stronger request handling, and a production database.
