# Mini Project: Blog API with Users and Categories

This project brings together the main Chapter 11 Django REST Framework
concepts in one API:

- token authentication and user linking
- permissions for authors and staff users
- anonymous and authenticated-user throttling
- filtering, searching, and ordering
- page-number pagination
- nested serializers for authors and categories

The API supports blog posts and reusable categories. A post author is always
taken from the authenticated request, so a client cannot submit someone else's
user ID as the author.

## Locate the Project

Project folder:

```text
Ch_11_DRF_Advanced_&_Real_World_APIs/mini_project_blog_api/
```

From the repository root, run:

```bash
cd 'Ch_11_DRF_Advanced_&_Real_World_APIs/mini_project_blog_api'
```

## Request Flow

```text
Client
  -> TokenAuthentication or SessionAuthentication
  -> permissions
  -> throttling
  -> filters/search/ordering
  -> pagination
  -> PostViewSet
  -> nested PostSerializer
  -> JSON response
```

## Project Structure

```text
mini_project_blog_api/
|-- manage.py
|-- requirements.txt
|-- blog_project/
|   |-- settings.py
|   `-- urls.py
`-- blog/
    |-- models.py
    |-- serializers.py
    |-- permissions.py
    |-- pagination.py
    |-- views.py
    |-- urls.py
    `-- tests.py
```

## 1. Models and User Linking

`Category` stores reusable category names and slugs. `Post` stores the article,
links to Django's built-in user model through `author`, and links to a category.

```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    published = models.BooleanField(default=False)
```

`PostViewSet.perform_create()` sets the author from `request.user`:

```python
def perform_create(self, serializer):
    serializer.save(author=self.request.user)
```

The category is protected from deletion while posts still use it.

## 2. Nested Serializers

Post responses include nested author and category objects:

```json
{
    "id": 1,
    "title": "Filtering Blog Posts",
    "content": "Use query parameters to build useful APIs.",
    "author": {
        "id": 2,
        "username": "asha"
    },
    "category": {
        "id": 1,
        "name": "Django",
        "slug": "django",
        "post_count": 3
    },
    "published": true,
    "created_at": "2026-10-17T10:00:00Z",
    "updated_at": "2026-10-17T10:00:00Z"
}
```

`author` and `category` are read-only nested representations. Clients send
`category_id` when creating or updating a post.

## 3. Authentication and Permissions

The API accepts either:

- `TokenAuthentication` for scripts and mobile clients
- `SessionAuthentication` for the browsable API and same-site clients

Get a token with:

```bash
curl -X POST http://127.0.0.1:8000/api-token-auth/ \
    -H "Content-Type: application/json" \
    -d '{"username":"asha","password":"strong-pass-123"}'
```

Use the returned token on protected requests:

```bash
curl http://127.0.0.1:8000/api/posts/ \
    -H "Authorization: Token YOUR_TOKEN"
```

### Permission rules

- Anyone can read posts and categories.
- An authenticated user can create a post.
- Only the post author can update or delete that post.
- Only staff users can create, update, or delete categories.
- Registration is public but throttled.

Create a user through the public registration endpoint:

```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
    -H "Content-Type: application/json" \
    -d '{"username":"asha","email":"asha@example.com","password":"strong-pass-123"}'
```

Use `createsuperuser` to create a staff account for category management.

## 4. Throttling

Global DRF throttles are configured in `blog_project/settings.py`:

| Client | Throttle key | Limit |
| --- | --- | --- |
| Anonymous client | IP address | 20 requests/hour |
| Authenticated user | User ID | 100 requests/hour |

Once a client exceeds its limit, DRF responds with `429 Too Many Requests`.
The limits are intentionally small enough to observe while learning.

## 5. Filtering, Searching, and Ordering

Post list requests support these query parameters:

| Feature | Query parameter | Example |
| --- | --- | --- |
| Filter by category | `category` | `/api/posts/?category=1` |
| Filter by author | `author` | `/api/posts/?author=2` |
| Filter by published state | `published` | `/api/posts/?published=true` |
| Search text and relationships | `search` | `/api/posts/?search=django` |
| Order results | `ordering` | `/api/posts/?ordering=-created_at` |

Search checks post titles, content, author usernames, and category names.
Multiple ordering fields are supported, for example:

```text
/api/posts/?search=api&ordering=-published,title
```

Categories support `slug` filtering, name search, and name or ID ordering.

## 6. Pagination

Post lists use `PageNumberPagination` with five results per page. Clients can
request another page and adjust the page size up to the configured maximum of
20:

```text
/api/posts/?page=2
/api/posts/?page=1&page_size=10
```

A paginated response contains `count`, `next`, `previous`, and `results`.

## 7. API Endpoints

### Authentication and users

| Method | URL | Purpose | Auth |
| --- | --- | --- | --- |
| `POST` | `/api/register/` | Register a user | Public |
| `POST` | `/api-token-auth/` | Obtain an auth token | Public |

### Categories

| Method | URL | Purpose |
| --- | --- | --- |
| `GET` | `/api/categories/` | List categories |
| `POST` | `/api/categories/` | Create a category; staff only |
| `GET` | `/api/categories/<id>/` | Retrieve a category |
| `PATCH` | `/api/categories/<id>/` | Edit a category; staff only |
| `DELETE` | `/api/categories/<id>/` | Delete a category; staff only |

### Posts

| Method | URL | Purpose |
| --- | --- | --- |
| `GET` | `/api/posts/` | List posts |
| `POST` | `/api/posts/` | Create a post; login required |
| `GET` | `/api/posts/<id>/` | Retrieve a post |
| `PUT` or `PATCH` | `/api/posts/<id>/` | Edit your own post |
| `DELETE` | `/api/posts/<id>/` | Delete your own post |

## 8. Install and Run

Run these commands from this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/`.

Open these URLs in a browser:

- `http://127.0.0.1:8000/api/posts/` for the posts browsable API.
- `http://127.0.0.1:8000/api/categories/` for the categories API.
- `http://127.0.0.1:8000/api-auth/login/` for DRF session login.
- `http://127.0.0.1:8000/admin/` for Django admin.

The browsable API uses the standard DRF session login at
`http://127.0.0.1:8000/api-auth/login/`. Token clients should use
`/api-token-auth/` as shown above.

## Demo the API

Use a second terminal while the server is running.

### 1. Register a user

```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
    -H 'Content-Type: application/json' \
    -d '{"username":"asha","email":"asha@example.com","password":"strong-pass-123"}'
```

### 2. Get an authentication token

```bash
curl -X POST http://127.0.0.1:8000/api-token-auth/ \
    -H 'Content-Type: application/json' \
    -d '{"username":"asha","password":"strong-pass-123"}'
```

Copy the returned token and set it in your terminal:

```bash
export TOKEN='paste-token-here'
```

### 3. Create a category and post

Category changes require a staff user. Create one with
`python manage.py createsuperuser`, then use its token for this request:

```bash
curl -X POST http://127.0.0.1:8000/api/categories/ \
    -H "Authorization: Token $TOKEN" \
    -H 'Content-Type: application/json' \
    -d '{"name":"Django"}'
```

Copy the category `id` and use it to create a post:

```bash
curl -X POST http://127.0.0.1:8000/api/posts/ \
    -H "Authorization: Token $TOKEN" \
    -H 'Content-Type: application/json' \
    -d '{"title":"My first API post","content":"Learning DRF advanced features.","category_id":1,"published":true}'
```

### 4. Demonstrate advanced features

```bash
curl 'http://127.0.0.1:8000/api/posts/?search=DRF&ordering=-created_at'
curl 'http://127.0.0.1:8000/api/posts/?page=1&page_size=5'
curl "http://127.0.0.1:8000/api/posts/1/" \
    -H "Authorization: Token $TOKEN"
```

The post response demonstrates nested `author` and `category` data. Try editing
the post with a different user's token to demonstrate the `403 Forbidden`
permission response.

## What to Show in a Demo

1. Register a user and obtain a token.
2. Create a category as a staff user.
3. Create a post and show that the authenticated user becomes its author.
4. Open the post list and point out the nested author and category objects.
5. Demonstrate search, filtering, ordering, and pagination query parameters.
6. Attempt to edit another user's post and show the permission failure.
7. Explain token authentication, permissions, throttling, and serializers.

## 9. Run Tests

```bash
python manage.py test
```

The tests cover registration, nested responses, authenticated author linking,
owner permissions, filtering, search, and pagination.

## Production Notes

The settings use SQLite, debug mode, and a development secret key for learning.
Use environment variables for secrets, set `DEBUG = False`, configure allowed
hosts, use HTTPS, and choose production database and token-management practices
before deploying.
