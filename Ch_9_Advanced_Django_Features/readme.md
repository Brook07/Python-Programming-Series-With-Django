# Chapter 9: Advanced Django Features

This chapter brings together the Django features used in larger applications. You will move from function-based views and simple templates to reusable class-based views, custom request processing, signals, a custom user model, and email notifications.

Use this README as a learning path and implementation checklist. Build each section separately before combining everything in the mini project.

---

## 1) Chapter goals

By the end of this chapter, you should be able to:

1. Use `ListView`, `DetailView`, `CreateView`, `UpdateView`, and `DeleteView`.
2. Add extra data to every template with a custom context processor.
3. Create middleware that observes or changes a request and response.
4. Use `pre_save` and `post_save` signals responsibly.
5. Create a custom user model with `AbstractUser`.
6. Send email using the console backend during development and SMTP in production.
7. Combine these features into a user notification system.

### The main request flow

```text
Browser request
	-> Middleware
	-> URL resolver
	-> Class-based view
	-> Model/database
	-> Template context processor
	-> Template response
	-> Middleware
	-> Browser response
```

Signals run when selected model events occur, such as before or after a model is saved. They are useful for side effects, but they should not hide important business logic.

---

## 2) Recommended learning order

Complete the topics in this order:

1. Review function-based views, models, templates, forms, and authentication.
2. Learn class-based views and URL parameters.
3. Add a custom context processor.
4. Create and test middleware.
5. Create a custom user model before the first migration of a new project.
6. Learn `pre_save` and `post_save` signals.
7. Configure console email, then SMTP email.
8. Build the User Notification System.
9. Add tests for each integration point.

---

## 3) Class-based views

### What to learn

Class-based views package common request-handling behavior into reusable classes. They reduce repeated code and provide hooks such as `get_queryset()`, `get_context_data()`, `form_valid()`, and `dispatch()`.

### Important generic views

1. `ListView` displays a list of objects.
2. `DetailView` displays one object.
3. `CreateView` creates an object with a form.
4. `UpdateView` edits an existing object.
5. `DeleteView` deletes an existing object after confirmation.
6. `TemplateView` renders a template when no model form is required.

### Basic example

```python
# notifications/views.py
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView

from .models import Notification


class NotificationListView(LoginRequiredMixin, ListView):
	model = Notification
	template_name = "notifications/notification_list.html"
	context_object_name = "notifications"
	paginate_by = 10

	def get_queryset(self):
		return Notification.objects.filter(
			recipient=self.request.user
		).order_by("-created_at")


class NotificationDetailView(LoginRequiredMixin, DetailView):
	model = Notification
	template_name = "notifications/notification_detail.html"
	context_object_name = "notification"

	def get_queryset(self):
		return Notification.objects.filter(recipient=self.request.user)
```

### What to practise

1. Set `model`, `template_name`, and `context_object_name`.
2. Filter records using `self.request.user`.
3. Add pagination with `paginate_by`.
4. Use `LoginRequiredMixin` for private pages.
5. Override `get_context_data()` only when extra context is needed.
6. Use `get_queryset()` to enforce ownership and permissions.

### URL configuration

```python
# notifications/urls.py
from django.urls import path

from .views import NotificationDetailView, NotificationListView

app_name = "notifications"

urlpatterns = [
	path("", NotificationListView.as_view(), name="list"),
	path("<int:pk>/", NotificationDetailView.as_view(), name="detail"),
]
```

Never rely only on hiding a link in a template. Filter the queryset so a user cannot access another user's object by changing the URL.

---

## 4) Custom context processors

### What to learn

A context processor is a function that adds values to the context of every template rendered by Django. It is useful for small, common values such as the unread notification count.

### Example

```python
# notifications/context_processors.py
from .models import Notification


def notification_summary(request):
	if not request.user.is_authenticated:
		return {"unread_notification_count": 0}

	return {
		"unread_notification_count": Notification.objects.filter(
			recipient=request.user,
			is_read=False,
		).count(),
	}
```

Register it in `settings.py`:

```python
TEMPLATES = [
	{
		"OPTIONS": {
			"context_processors": [
				# Keep Django's default context processors here too.
				"notifications.context_processors.notification_summary",
			],
		},
	},
]
```

Use it in any template:

```html
<a href="{% url 'notifications:list' %}">
	Notifications ({{ unread_notification_count }})
</a>
```

### Good practices

1. Return small, commonly used values.
2. Handle anonymous users safely.
3. Avoid expensive queries on every page.
4. Use caching or a dedicated service if the calculation becomes expensive.

---

## 5) Custom middleware

### What to learn

Middleware is a layer around Django's request and response processing. A middleware class can inspect a request before the view runs and inspect or modify the response afterward.

### Example: request timing middleware

```python
# core/middleware.py
import time


class RequestTimingMiddleware:
	def __init__(self, get_response):
		self.get_response = get_response

	def __call__(self, request):
		started_at = time.perf_counter()
		response = self.get_response(request)
		elapsed_ms = (time.perf_counter() - started_at) * 1000
		response["X-Request-Time-ms"] = f"{elapsed_ms:.2f}"
		return response
```

Register it in `settings.py`:

```python
MIDDLEWARE = [
	# Keep security, session, authentication, and message middleware enabled.
	"core.middleware.RequestTimingMiddleware",
]
```

In a real project, add the custom middleware alongside the existing Django middleware rather than replacing the whole list.

### Middleware exercises

1. Log the authenticated user's username.
2. Add a request ID response header.
3. Redirect users to a profile setup page when required.
4. Record timing information without exposing sensitive data.

Remember that middleware runs for many requests. Keep it fast and avoid database queries unless they are necessary.

---

## 6) Signals: `pre_save` and `post_save`

### What to learn

Signals allow code to respond to model events.

1. `pre_save` runs before a model is saved.
2. `post_save` runs after a model is saved.
3. `created` is `True` in `post_save` when the object was newly created.
4. Signals must be imported from the app configuration so they are registered.

### Example signal

```python
# notifications/signals.py
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from accounts.models import User
from .models import Notification


@receiver(pre_save, sender=User)
def normalize_user_email(sender, instance, **kwargs):
	instance.email = instance.email.strip().lower()


@receiver(post_save, sender=User)
def notify_new_user(sender, instance, created, **kwargs):
	if created:
		Notification.objects.create(
			recipient=instance,
			title="Welcome",
			message="Your account was created successfully.",
		)
```

Load the signals in `apps.py`:

```python
# notifications/apps.py
from django.apps import AppConfig


class NotificationsConfig(AppConfig):
	default_auto_field = "django.db.models.BigAutoField"
	name = "notifications"

	def ready(self):
		from . import signals  # noqa: F401
```

Use the app config in `INSTALLED_APPS` when needed:

```python
"notifications.apps.NotificationsConfig",
```

### Signal cautions

1. Do not create an accidental infinite save loop.
2. Keep signal handlers small and predictable.
3. Remember that bulk updates do not call `save()` for each object.
4. Use services or explicit application logic for complex workflows.
5. Test both the created and updated paths.

---

## 7) Custom user model with `AbstractUser`

### What to learn

Starting with a custom user model makes it easier to add fields and authentication behavior later. Create it at the beginning of a new project, before running the first migrations that depend on the user model.

### Model example

```python
# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
	email = models.EmailField(unique=True)
	receive_notifications = models.BooleanField(default=True)
```

Configure it in `settings.py`:

```python
AUTH_USER_MODEL = "accounts.User"
```

Use `settings.AUTH_USER_MODEL` for relationships:

```python
# notifications/models.py
from django.conf import settings
from django.db import models


class Notification(models.Model):
	recipient = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="notifications",
	)
	title = models.CharField(max_length=200)
	message = models.TextField()
	is_read = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
```

In application code, use `get_user_model()` instead of importing Django's default `User` class directly:

```python
from django.contrib.auth import get_user_model

User = get_user_model()
```

### Checklist

1. Create an `accounts` app.
2. Define `User(AbstractUser)`.
3. Set `AUTH_USER_MODEL`.
4. Use `settings.AUTH_USER_MODEL` in model relationships.
5. Run migrations and create a superuser.
6. Test login, logout, admin access, and user creation.

If the project already has migrations using Django's default user model, changing the user model later requires a careful migration plan. For practice, use a fresh project database.

---

## 8) Email with console and SMTP backends

### Console backend for development

The console backend prints email content in the terminal instead of sending it.

```python
# settings.py
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "webmaster@example.com"
```

### Sending an email

```python
from django.core.mail import send_mail


send_mail(
	subject="New notification",
	message="You have a new notification.",
	from_email=None,
	recipient_list=[user.email],
	fail_silently=False,
)
```

### SMTP configuration

Use environment variables for credentials and provider settings. Do not commit passwords, app passwords, or API keys.

```python
# settings.py
import os

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = os.environ["EMAIL_HOST"]
EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "587"))
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ["EMAIL_HOST_USER"]
EMAIL_HOST_PASSWORD = os.environ["EMAIL_HOST_PASSWORD"]
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

### Email exercises

1. Send a welcome email after user registration.
2. Send a notification email only when the user allows notifications.
3. Test email delivery with the console backend.
4. Use `send_mass_mail()` for multiple messages when appropriate.
5. Move slow email work to a background task in a production application.

---

## 9) Mini project: User Notification System

### Project goal

Build a notification feature where authenticated users can view, read, and manage their notifications. A new user receives a welcome notification, and selected application events can create an email notification.

### Suggested apps

```text
project/
├── accounts/
├── notifications/
└── core/
```

### Core features

1. Custom user model based on `AbstractUser`.
2. Notification model with recipient, title, message, read status, and timestamp.
3. `ListView` for the logged-in user's notifications.
4. `DetailView` for one notification.
5. `UpdateView` or a small POST action to mark a notification as read.
6. Context processor for the unread count in the navigation bar.
7. `post_save` signal that creates a welcome notification.
8. Optional `pre_save` signal for email normalization.
9. Middleware that adds a request ID or records request timing.
10. Console email during development and SMTP configuration for deployment.

### Suggested URLs

```text
/accounts/login/
/notifications/
/notifications/<id>/
/notifications/<id>/read/
```

### Suggested implementation steps

1. Create the project and `accounts`, `notifications`, and `core` apps.
2. Add the custom user model and configure `AUTH_USER_MODEL`.
3. Create and migrate the `Notification` model.
4. Register the model in the admin.
5. Add the class-based views and protected URLs.
6. Add templates for the list, detail, and empty-list states.
7. Add the unread-count context processor.
8. Add the welcome `post_save` signal and register it in `AppConfig.ready()`.
9. Add middleware and verify its response header.
10. Configure the console email backend and test an email.
11. Add SMTP settings through environment variables.
12. Write tests and verify permissions with two different users.

### Definition of done

- [ ] A user can register and log in.
- [ ] A new user gets one welcome notification.
- [ ] Users can see only their own notifications.
- [ ] Users can open a notification and mark it as read.
- [ ] The navigation shows the correct unread count.
- [ ] The custom middleware adds its expected header or log entry.
- [ ] Email output appears in the console backend.
- [ ] SMTP credentials are loaded from environment variables.
- [ ] Tests cover views, signals, permissions, and email behavior.

---

## 10) Testing checklist

Write focused tests for:

1. `ListView` returns only the logged-in user's notifications.
2. `DetailView` returns `404` for another user's notification.
3. The context processor returns zero for anonymous users.
4. `post_save` creates a notification only for a new user.
5. The `pre_save` handler normalizes email addresses.
6. The middleware adds the expected response header.
7. Email is sent with the console backend using Django's test email tools.
8. The unread count changes after a notification is marked as read.

Run the project checks with:

```bash
python manage.py check
python manage.py test
```

---

## 11) Final revision questions

1. When should you choose a class-based view over a function-based view?
2. Why should a context processor avoid expensive work?
3. What is the difference between `pre_save` and `post_save`?
4. Why should the custom user model be created early?
5. Why should notification ownership be enforced in `get_queryset()`?
6. Why is the console email backend useful during development?
7. Which work should move outside the request-response cycle in production?

After answering these questions and completing the mini project, you should be ready to structure more reusable and maintainable Django applications.
