* [ ] 

# Django Messages Framework

This chapter explains how to show small, temporary messages to users in a Django website.

Examples of messages are:

- `Success`: The form was saved successfully.
- `Info`: Here is some useful information.
- `Warning`: Please check something before continuing.
- `Error`: Something went wrong.

## How It Works

The process is simple:

1. The user submits a form.
2. The view processes the form.
3. The view creates a message, such as `messages.success(...)`.
4. Django stores the message temporarily.
5. Django sends the user to another page or renders a template.
6. The template reads the message and displays it.
7. The message is normally removed after it is displayed.

In short:

```text
User submits form -> View saves data -> Django creates message -> Template displays message
```

## Step 1: Check `settings.py`

Django projects created normally already include most of this configuration. Check that these entries exist:

```python
# settings.py

INSTALLED_APPS = [
    # ...
    'django.contrib.sessions',
    'django.contrib.messages',
]

MIDDLEWARE = [
    # ...
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

TEMPLATES = [
    {
        # ...
        'OPTIONS': {
            'context_processors': [
                # ...
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
```

`MessageMiddleware` helps Django remember the message between requests. The context processor makes messages available inside templates.

## Step 2: Add a Message in a View

Import `messages` and call the appropriate method after an action succeeds or fails:

```python

views.py
from django.contrib import messages
from django.shortcuts import redirect, render


def register(request):
    if request.method == 'POST':
        # Validate and save the form here.
        messages.success(request, 'Registration completed successfully.')
        return redirect('register')

    return render(request, 'register.html')
```

The first argument must be `request`:

```python
messages.success(request, 'Saved successfully.')
messages.info(request, 'Please read this information.')
messages.warning(request, 'Please check your input.')
messages.error(request, 'Unable to save the data.')
```

For a form, add the success message only after `form.is_valid()` and `form.save()`:

```python
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your account was created.')
            return redirect('register')

        messages.error(request, 'Please correct the errors below.')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})
```

## Step 3: Display Messages in the Template

Put this code in the template, usually near the top of the page:

```html
<!-- register.html -->
{% if messages %}
  {% for message in messages %}
    <div class="alert alert-{{ message.tags }}">
      {{ message }}
    </div>
  {% endfor %}
{% endif %}
```

`message` contains the text. `message.tags` contains the type, such as `success`, `info`, `warning`, or `error`.

Without CSS, the message will still work. With Bootstrap, the common class is `alert alert-success`, `alert alert-danger`, and so on.

## Step 4: Connect the URL

Make sure the URL points to your view:

```python
# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
]
```

Important: the document's example uses `admin.site.urls` for the registration path. That is incorrect for this feature. A form page should point to the view, for example `views.register`.

## Optional: Change the Error CSS Name

Some CSS frameworks use `danger` instead of Django's default `error` class. Map it in `settings.py`:

```python
from django.contrib.messages import constants as message_constants

MESSAGE_TAGS = {
    message_constants.ERROR: 'danger',
}
```

Then `messages.error(...)` produces the `danger` tag.

## Common Problems

### The message does not appear

Check these items:

- `django.contrib.messages` is in `INSTALLED_APPS`.Write Short notes (ANY TWO)
  a. Spiral model of software development
  b. Use of CASE tools during system analysis
  c. Walkthrough as a product review technique
- `MessageMiddleware` is in `MIDDLEWARE`.
- The messages context processor is configured.
- The template contains `{% for message in messages %}`.
- The view passes `request` to the message function.
- The URL points to the correct view.

### The message appears twice

Messages are temporary. Usually this happens when the same message is added in more than one place, or when the page is rendered and redirected in an unexpected way.

## Main Idea

Use the Messages Framework whenever you want to tell the user what happened after an action. Add the message in the view and display all pending messages in the template.
