# DRF Throttling — Teacher API Projects

Two separate Django REST Framework projects demonstrating different throttling strategies.

---

## Project 1: teacherapi_anon_user
**Throttle Type: AnonRateThrottle + UserRateThrottle**

### What it does
- **AnonRateThrottle**: Limits unauthenticated (anonymous) users by their IP address.  
  Rate: `3 requests/day`
- **UserRateThrottle**: Limits authenticated (logged-in) users by their user ID.  
  Rate: `5 requests/hour`

### Setup & Run
```bash
cd teacherapi_anon_user
pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### API Endpoints
| Method | URL | Action |
|--------|-----|--------|
| GET    | /teacherapi/teachers/         | List all teachers |
| POST   | /teacherapi/teachers/         | Create teacher    |
| GET    | /teacherapi/teachers/<id>/    | Get one teacher   |
| PUT    | /teacherapi/teachers/<id>/    | Update teacher    |
| DELETE | /teacherapi/teachers/<id>/    | Delete teacher    |

---

## Project 2: teacherapi_scoped
**Throttle Type: ScopedRateThrottle**

### What it does
Assigns DIFFERENT rate limits to DIFFERENT endpoints using `throttle_scope`:
- **`view_teacher`** scope (List + Retrieve): `5 requests/hour`
- **`modify_teacher`** scope (Create + Update + Destroy): `2 requests/day`

This is more flexible — read endpoints get a relaxed limit, write endpoints get a strict limit.

### Setup & Run
```bash
cd teacherapi_scoped
pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### API Endpoints
| Method | URL | Scope | Limit |
|--------|-----|-------|-------|
| GET    | /teacherapi/teachers/              | view_teacher   | 5/hour |
| GET    | /teacherapi/teachers/<id>/         | view_teacher   | 5/hour |
| POST   | /teacherapi/teachers/create/       | modify_teacher | 2/day  |
| PUT    | /teacherapi/teachers/<id>/update/  | modify_teacher | 2/day  |
| DELETE | /teacherapi/teachers/<id>/delete/  | modify_teacher | 2/day  |

---

## Key Concepts

| Throttle Class       | Key Used          | Best For |
|----------------------|-------------------|----------|
| AnonRateThrottle     | IP address        | Limiting unknown visitors |
| UserRateThrottle     | User ID           | Limiting logged-in users globally |
| ScopedRateThrottle   | scope + user/IP   | Different limits per endpoint group |
