# Student Serialization API

A small Django REST Framework project that demonstrates how a database model is converted into JSON and returned from an HTTP endpoint.

## What It Does

The project exposes a student list API at:

```text
GET http://127.0.0.1:8000/stuinfo/
```

The endpoint reads `Student` records from the database, serializes them, and returns JSON.

## Request Flow

```text
Browser requests /stuinfo/
        |
        v
Django matches api/urls.py
        |
        v
student_list view queries Student.objects.all()
        |
        v
StudentSerializer converts model objects to Python data
        |
        v
JsonResponse sends JSON to the browser
```

## Project Code

### Model

`api/models.py` defines the database table:

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll = models.IntegerField()
    city = models.CharField(max_length=100)
```

### Serializer

`serilizers.py` converts `Student` objects into JSON-compatible data:

```python
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'roll', 'city']
```

### View

`api/views.py` gets all students and returns the serialized data:

```python
from django.http import JsonResponse
from .models import Student
from serilizers import StudentSerializer


def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return JsonResponse(serializer.data, safe=False)
```

### URL

`api/urls.py` connects `/stuinfo/` to the view:

```python
from django.urls import path
from .views import student_list

urlpatterns = [
    path('stuinfo/', student_list, name='student-list'),
]
```

## Setup

Activate the virtual environment that contains Django and DRF:

```bash
source /home/utsav/Documents/Python-Programming-Series/venv/bin/activate
```

Install dependencies if needed:

```bash
python -m pip install django djangorestframework
```

Create and apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

## Add Test Data

Create a student from the Django shell:

```bash
python manage.py shell -c "from api.models import Student; Student.objects.create(name='Alex', roll=1, city='London')"
```

Then open `http://127.0.0.1:8000/stuinfo/`.

Example response:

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

## Useful Commands

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
