# Chapter 8: Authentication & Authorization

This chapter explains how Django identifies users, controls access to pages, and protects user-owned data. You will build login, logout, registration, password workflows, permissions, groups, and a user-specific blog dashboard.

Use this README as a step-by-step learning path. Test every access rule with both an anonymous user and a logged-in user who does not own the requested data.

---

## 1) Chapter goals

By the end of this chapter, you should be able to:

1. Explain Django's authentication and authorization system.
2. Register users and authenticate them securely.
3. Build login and logout workflows.
4. Add password reset and password change pages.
5. Protect views with `login_required` and `user_passes_test`.
6. Use groups and model permissions.
7. Write custom permission decorators.
8. Build a blog dashboard where each user manages only their own posts.
9. Test authentication, ownership, permissions, and redirects.

### Authentication versus authorization

1. **Authentication** asks: Who is the user?
2. **Authorization** asks: What is this user allowed to do?

The usual request flow is:

```text
User submits credentials
	-> Django authenticates the user
	-> Django creates a session
	-> request.user identifies the user on later requests
	-> permissions and ownership rules decide what the user may do
```

---

## 2) Django authentication system overview

Django provides ready-made tools for:

1. The user model and password hashing.
2. `authenticate()` and `login()`.
3. `logout()`.
4. Sessions and `request.user`.
5. Authentication forms and password forms.
6. Login-required redirects.
7. Groups and model permissions.
8. Admin authentication.

Make sure these apps and middleware are enabled in `settings.py`:

```python
INSTALLED_APPS = [
	"django.contrib.auth",
	"django.contrib.contenttypes",
	"django.contrib.sessions",
	"django.contrib.messages",
]

MIDDLEWARE = [
	"django.contrib.sessions.middleware.SessionMiddleware",
	"django.contrib.auth.middleware.AuthenticationMiddleware",
	"django.contrib.messages.middleware.MessageMiddleware",
]
```

Useful settings:

```python
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "blog:dashboard"
LOGOUT_REDIRECT_URL = "accounts:login"
```

The `AuthenticationMiddleware` adds `request.user`. For anonymous visitors, it is an `AnonymousUser` rather than `None`.

---

## 3) User registration

### What to learn

Registration creates a user and stores a securely hashed password. Never save a raw password directly with `User.objects.create()` or by assigning `user.password`.

### Basic registration form

```python
# accounts/forms.py
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
	class Meta:
		model = User
		fields = ["username", "email", "password1", "password2"]
```

### Registration view

```python
# accounts/views.py
from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import RegistrationForm


def register(request):
	if request.user.is_authenticated:
		return redirect("blog:dashboard")

	if request.method == "POST":
		form = RegistrationForm(request.POST)
		if form.is_valid():
			user = form.save()
			login(request, user)
			return redirect("blog:dashboard")
	else:
		form = RegistrationForm()

	return render(request, "accounts/register.html", {"form": form})
```

### Registration checklist

1. Use `UserCreationForm` or a form based on it.
2. Validate both password fields.
3. Use `form.save()` so Django hashes the password.
4. Log the user in only after successful registration.
5. Show validation errors in the template.
6. Add a unique email rule if the project requires it.

If the project uses a custom user model, use a custom form based on that model instead of importing Django's default `User` class.

---

## 4) Login and logout

### Built-in authentication views

Django provides `LoginView` and `LogoutView`. Add them to the account URLs:

```python
# accounts/urls.py
from django.contrib.auth import views as auth_views
from django.urls import path

from .views import register

app_name = "accounts"

urlpatterns = [
	path("register/", register, name="register"),
	path(
		"login/",
		auth_views.LoginView.as_view(template_name="accounts/login.html"),
		name="login",
	),
	path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
```

The login template should contain a POST form with a CSRF token:

```html
<form method="post">
	{% csrf_token %}
	{{ form.as_p }}
	<button type="submit">Log in</button>
</form>
```

Use a POST form for logout and include `{% csrf_token %}`. Do not treat logout as an unprotected state-changing GET link.

### What to practise

1. Redirect anonymous users to the login page.
2. Preserve the original destination with the `next` parameter.
3. Display the current user's name with `request.user`.
4. Display different navigation links for authenticated and anonymous users.
5. Verify that logout destroys the authenticated session.

---

## 5) Password reset and password change

### Password reset workflow

Django's built-in password reset views implement the usual flow:

```text
Forgot password
	-> Enter email
	-> Receive reset email
	-> Open one-time link
	-> Enter and confirm a new password
	-> Log in with the new password
```

Add the views:

```python
# accounts/urls.py
from django.contrib.auth import views as auth_views
from django.urls import path

urlpatterns = [
	path(
		"password-reset/",
		auth_views.PasswordResetView.as_view(
			template_name="accounts/password_reset_form.html",
			email_template_name="accounts/password_reset_email.html",
			subject_template_name="accounts/password_reset_subject.txt",
		),
		name="password_reset",
	),
	path(
		"password-reset/done/",
		auth_views.PasswordResetDoneView.as_view(
			template_name="accounts/password_reset_done.html",
		),
		name="password_reset_done",
	),
	path(
		"reset/<uidb64>/<token>/",
		auth_views.PasswordResetConfirmView.as_view(
			template_name="accounts/password_reset_confirm.html",
		),
		name="password_reset_confirm",
	),
	path(
		"reset/complete/",
		auth_views.PasswordResetCompleteView.as_view(
			template_name="accounts/password_reset_complete.html",
		),
		name="password_reset_complete",
	),
]
```

For development, use the console email backend:

```python
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "noreply@example.com"
```

### Password change for logged-in users

Use `PasswordChangeView` and `PasswordChangeDoneView` for users who know their current password:

```python
path(
	"password-change/",
	auth_views.PasswordChangeView.as_view(
		template_name="accounts/password_change_form.html",
		success_url="/accounts/password-change/done/",
	),
	name="password_change",
),
```

Prefer a named URL or `reverse_lazy()` for the success URL in a larger project.

### Security points

1. Do not reveal whether an email address exists in a password reset response.
2. Use HTTPS in production.
3. Keep password reset tokens private and short-lived.
4. Do not log passwords or reset links.
5. Test expired and invalid reset tokens.

---

## 6) Protecting views with decorators

### `login_required`

Use `login_required` when any authenticated user may access a view:

```python
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard(request):
	return render(request, "blog/dashboard.html")
```

The equivalent class-based view mixin is `LoginRequiredMixin`.

### `user_passes_test`

Use `user_passes_test` for a condition that is not covered by login status:

```python
from django.contrib.auth.decorators import user_passes_test


def is_editor(user):
	return user.is_authenticated and user.groups.filter(name="Editors").exists()


@user_passes_test(is_editor)
def editor_dashboard(request):
	return render(request, "blog/editor_dashboard.html")
```

Set `login_url` when unauthenticated users should be redirected to a specific page. Remember that a decorator protects the view, but object ownership must still be checked in the query.

---

## 7) Groups and model permissions

### Django's default model permissions

For most models, Django creates these permissions:

1. `add_modelname`
2. `change_modelname`
3. `delete_modelname`
4. `view_modelname`

A user can receive permissions directly or through a group.

### Creating a group in the admin

1. Open the Django admin.
2. Create a group called `Editors`.
3. Give it the blog permissions needed to view or change posts.
4. Add selected users to the group.
5. Test access using a user in the group and a user outside it.

### Checking permissions

```python
if request.user.has_perm("blog.change_post"):
	# Show the edit action.
	pass
```

In a template:

```django
{% if perms.blog.change_post %}
	<a href="{% url 'blog:post_edit' post.pk %}">Edit</a>
{% endif %}
```

Do not rely only on hiding the edit link. The view must enforce the permission too.

### Custom model permissions

```python
class Post(models.Model):
	# fields...

	class Meta:
		permissions = [
			("publish_post", "Can publish blog posts"),
		]
```

After adding the permission, run migrations and assign it to the appropriate group or user.

---

## 8) Custom permission decorators

Create a reusable decorator when the same access rule appears in several function-based views:

```python
# blog/decorators.py
from functools import wraps

from django.core.exceptions import PermissionDenied


def permission_required(permission):
	def decorator(view):
		@wraps(view)
		def wrapped(request, *args, **kwargs):
			if not request.user.is_authenticated:
				raise PermissionDenied
			if not request.user.has_perm(permission):
				raise PermissionDenied
			return view(request, *args, **kwargs)

		return wrapped

	return decorator
```

Use it like this:

```python
from .decorators import permission_required


@permission_required("blog.publish_post")
def publish_post(request, post_id):
	# Publish the selected post after checking its ownership or editorial access.
	pass
```

For a real project, decide whether denied users should receive a `403` response or be redirected. Use Django's built-in `permission_required` decorator when it already matches the required behavior.

---

## 9) Mini project: User-Specific Blog Dashboard

### Project goal

Build a private dashboard where each user can create, view, edit, and delete their own blog posts. Editors can review or publish posts according to group permissions.

### Suggested structure

```text
project/
├── accounts/
├── blog/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── templates/
	├── accounts/
	└── blog/
```

### Suggested model

```python
# blog/models.py
from django.conf import settings
from django.db import models


class Post(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="blog_posts",
	)
	title = models.CharField(max_length=200)
	body = models.TextField()
	is_published = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]
		permissions = [
			("publish_post", "Can publish blog posts"),
		]
```

### Suggested dashboard behavior

1. Anonymous users are redirected to login.
2. The dashboard lists only `request.user`'s posts.
3. A user can create a post, and the view assigns the author from the session.
4. A user can edit or delete only their own post.
5. Editors can publish posts if they have `blog.publish_post`.
6. The template shows the correct actions for the current user's permissions.

### Ownership-safe queries

```python
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, UpdateView

from .models import Post


class DashboardView(LoginRequiredMixin, ListView):
	model = Post
	template_name = "blog/dashboard.html"
	context_object_name = "posts"

	def get_queryset(self):
		return Post.objects.filter(author=self.request.user)


class PostUpdateView(LoginRequiredMixin, UpdateView):
	model = Post
	fields = ["title", "body"]
	template_name = "blog/post_form.html"
	success_url = "/blog/dashboard/"

	def get_queryset(self):
		return Post.objects.filter(author=self.request.user)
```

The same ownership filter must be used for detail, update, and delete operations. Never fetch an object by primary key alone when the object is private.

### Assigning the author safely

```python
class PostCreateView(LoginRequiredMixin, CreateView):
	model = Post
	fields = ["title", "body"]
	template_name = "blog/post_form.html"
	success_url = "/blog/dashboard/"

	def form_valid(self, form):
		form.instance.author = self.request.user
		return super().form_valid(form)
```

Do not include `author` in the user-editable form fields. The server must assign it from the authenticated session.

---

## 10) Suggested project steps

1. Create the `accounts` and `blog` apps.
2. Configure authentication URLs and login settings.
3. Build registration, login, and logout pages.
4. Add password reset and password change workflows.
5. Create the `Post` model and run migrations.
6. Add the dashboard, create, detail, update, and delete views.
7. Add ownership-safe querysets to every private view.
8. Create an `Editors` group and assign the custom publish permission.
9. Add editor-only publish behavior.
10. Add templates, navigation, error messages, and empty states.
11. Test the project with multiple users.

---

## 11) Testing checklist

Write tests for:

1. Anonymous users are redirected from the dashboard to login.
2. Valid users can log in and log out.
3. Registration creates a user with a hashed password.
4. Invalid registration data displays form errors.
5. Password change requires the current password.
6. Password reset sends an email using Django's test email backend.
7. A user sees only their own posts.
8. A user cannot edit or delete another user's post, even with a changed URL ID.
9. New posts always use the authenticated user as the author.
10. Editors with `blog.publish_post` can publish posts.
11. Users without the permission receive a forbidden response or redirect.
12. Custom permission decorators reject anonymous and unauthorized users.

Run the checks with:

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py test
```

---

## 12) Security checklist

- [ ] Passwords are handled through Django forms and hashing utilities.
- [ ] Every POST form contains `{% csrf_token %}`.
- [ ] Private views require authentication.
- [ ] Object ownership is enforced in the queryset or service logic.
- [ ] Permissions are checked on the server, not only in templates.
- [ ] Password reset emails do not reveal whether an account exists.
- [ ] Sensitive settings and email credentials are stored in environment variables.
- [ ] Production uses HTTPS and secure cookie settings.
- [ ] Logout uses a protected POST action.
- [ ] Tests cover unauthorized access and ID-changing attacks.

---

## 13) Final revision questions

1. What is the difference between authentication and authorization?
2. How does Django make `request.user` available to a view?
3. Why should passwords never be assigned directly to `user.password`?
4. When should you use `login_required` versus `user_passes_test`?
5. Why is hiding a button in a template not an authorization check?
6. How do groups provide permissions to many users?
7. Why must a private queryset filter by the current user?
8. Why should the author field be assigned by the view instead of the form?
9. How can you test password reset without sending real email?

After completing the blog dashboard and its tests, you should understand both Django's built-in authentication workflow and the authorization rules needed to protect user-owned data.
