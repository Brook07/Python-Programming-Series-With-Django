# Python Programming Series With Django

This repository contains my learning journey through Python, data handling, Django, Django REST Framework (DRF), FastAPI, databases, and backend projects.

The purpose of this README is to work as a **revision guide and restart plan** after a one-month break from learning during exam season.

## Current Learning Status

| Chapters | Current status | What to do now |
| --- | --- | --- |
| 1-5 | Good understanding | Revise briefly and keep practicing through small examples. |
| 6 | Partial understanding | Relearn models, migrations, ORM, relationships, and the admin panel carefully. |
| 7-10 | Need revision and coding practice | Revisit the concepts, then build small features instead of only reading notes. |
| 11 | Currently studying | Make this the main focus after refreshing Chapters 6-10. |
| 12-13 | Not started or future work | Study after completing the DRF and API projects. |

## Recommended Restart Point

Do not restart the entire course from Chapter 1. Use a short refresh for Chapters 1-5, then rebuild confidence from Chapter 6 onward.

1. **Refresh Chapters 1-5:** review notes and run a few existing programs.
2. **Relearn Chapter 6:** practice a model, migration, admin registration, and common QuerySets.
3. **Practice Chapter 7:** build a small CRUD application with forms, validation, CSRF, messages, and pagination.
4. **Revise Chapters 8-9:** add authentication, permissions, class-based views, middleware, signals, and email to a project.
5. **Refresh Chapter 10:** create a basic Notes API using serializers, API views, status codes, ViewSets, and routers.
6. **Continue Chapter 11:** extend the API with authentication, permissions, filtering, pagination, and nested serializers.

The goal is not to memorize every topic before moving forward. Each revision stage should produce working code that can be tested and explained.

## Syllabus Revision Guide

### Chapter 1: Python Fundamentals

**Main topics:** Python setup, input/output, variables, data types, operators, conditions, loops, functions, arguments, return values, and scope.

**Revision target:** Be able to write a small command-line program without copying the control flow. Practice with a calculator, number guessing game, or menu-driven program.

**Repository area:** `Ch_1_Python_Fundamentals/`

### Chapter 2: Python Data Structures and OOP

**Main topics:** lists, tuples, sets, dictionaries, nested structures, comprehensions, file handling, exception handling, classes, objects, constructors, inheritance, encapsulation, and polymorphism.

**Revision target:** Be comfortable choosing the right data structure and designing a small class-based program. Revisit the CLI Student Record Manager idea.

**Repository area:** `Ch_2_Python_Data_Structures_&_OOP/`

### Chapter 3: NumPy and Pandas

**Main topics:** NumPy arrays, indexing, slicing, reshaping, broadcasting, vectorization, missing data, Pandas Series, DataFrames, CSV/Excel files, filtering, grouping, sorting, and basic analysis.

**Revision target:** Load a dataset, clean it, filter rows, group values, and summarize the results. The Student Marks Analyzer is a useful practice project.

**Repository area:** `Ch_3_Data_Handling_with_NumPy_&_Pandas/`

### Chapter 4: Django Project Setup and Architecture

**Main topics:** virtual environments, Django installation, projects, apps, URL routing, views, HTTP responses, and separation of concerns.

**Revision target:** Create a Django project from memory, connect an app, configure URLs, and return responses from views.

**Repository area:** `Ch_4_Django_Project_Setup_&_Architecture/`

### Chapter 5: Templates, Static Files, and Messages

**Main topics:** templates, template inheritance, context, control structures, static CSS/JavaScript/images, and the messages framework.

**Revision target:** Build a small dynamic page with a base template, child template, static styling, and a success or error message.

**Repository area:** `Ch_5_Templates_StaticFiles_And_Messages/`

### Chapter 6: Models, ORM, and Admin Panel

**Priority:** Relearn this chapter carefully. It is the foundation for Django CRUD work and most later APIs.

**Main topics:** models and fields, migrations, admin customization, QuerySets, `get()`, `filter()`, `exclude()`, ordering, `ForeignKey`, and `ManyToManyField`.

**Practice checklist:**

- Create models with suitable field types and relationships.
- Run `makemigrations` and `migrate`.
- Register and customize models in the admin panel.
- Query, filter, exclude, order, and update records.
- Explain the difference between a `ForeignKey` and a many-to-many relationship.

**Mini project:** Category-Based Blog Post System.

**Repository area:** `Ch_6_Models_ORM_Admin_Panel/`

### Chapter 7: Forms, ModelForms, and CRUD

**Priority:** Revise through coding practice.

**Main topics:** Django Forms, ModelForms, CSRF protection, Create/Read/Update/Delete views, validation, messages, pagination, and filtering.

**Practice checklist:**

- Build create, list, detail, update, and delete views.
- Validate form input and display errors.
- Use CSRF protection correctly.
- Add confirmation before deletion.
- Add pagination and a simple search or filter.

**Mini project:** Task Manager with CRUD functionality.

**Repository area:** `Ch_7_Forms_ModelForms_&_CRUD_Operations/`

### Chapter 8: Authentication and Authorization

**Main topics:** login, logout, registration, password reset/change, `login_required`, `user_passes_test`, groups, and custom permission decorators.

**Revision target:** Make records user-specific and protect views so users can only access actions they are authorized to perform.

**Mini project:** User-Specific Blog Dashboard.

**Repository area:** `Ch_8_Authenetication_&_Authorization/`

### Chapter 9: Advanced Django Features

**Main topics:** class-based views, custom context processors, middleware, signals, custom users with `AbstractUser`, and email backends.

**Revision target:** Understand when a class-based view is useful, how middleware participates in a request, and when signals are appropriate.

**Mini project:** User Notification System.

**Repository area:** `Ch_9_Advanced_Django_Features/`

### Chapter 10: Django REST Framework

**Main topics:** REST APIs, DRF setup, serializers, ModelSerializers, APIViews, GET/POST/PUT/DELETE, ViewSets, routers, browsable API, status codes, and API responses.

**Revision target:** Build and test a basic Notes API. Be able to explain the path from request to serializer to database and back to the response.

**Mini project:** Notes Management API.

**Project:** `Ch_10_Django_REST_Framework_(DRF)/project_4_notes_api(ModelViewSet)/`

### Chapter 11: DRF Advanced and Real-World APIs

**Current chapter:** This is the present focus.

**Main topics:** token authentication, linking users to data, permissions, throttling, filtering, searching, ordering, pagination, and nested serializers.

**Recommended order:**

1. Review serializers and ModelSerializers from Chapter 10.
2. Add users and token authentication.
3. Connect each resource to its owner with relationships.
4. Protect endpoints with permissions.
5. Add filtering, searching, and ordering.
6. Add pagination and throttling.
7. Finish with nested serializers and a complete API workflow.

**Mini project:** Blog API with users and categories.

**Project:** `Ch_11_DRF_Advanced_&_Real_World_APIs/mini_project_blog_api/`

**Repository area:** `Ch_11_DRF_Advanced_&_Real_World_APIs/`

The current serializer example demonstrates the basic JSON conversion flow:

```python
import json

python_data = {"name": "Sonam", "roll": 101}
json_data = json.dumps(python_data)  # Python object -> JSON string
python_data = json.loads(json_data)  # JSON string -> Python object
```

In DRF, serializers perform a broader job: they convert model/queryset data into representations for API responses and validate incoming data before it is saved.

### Chapter 12: Git and GitHub

**Main topics:** version control, repositories, commits, status, logs, branches, merging, rebasing, conflict resolution, pushing, pulling, cloning, and pull requests.

**Revision target:** Use Git throughout the remaining projects rather than postponing it. Keep commits small and meaningful, and write a README for each major project.

### Chapter 13: FastAPI, Capstone, and Career Preparation

**Main topics:** FastAPI, asynchronous programming, path/query parameters, JSON responses, Pydantic models, CRUD with SQLite/PostgreSQL, Swagger, Redoc, deployment preparation, resume writing, LinkedIn, and project management with Trello.

**Final project direction:** E-commerce API or microservice system with JWT authentication and deployment.

## Core Concepts to Recheck Before Chapter 11

- Python dictionaries, lists, functions, exceptions, and classes.
- Django models, migrations, relationships, and QuerySets.
- Forms, validation, CSRF, messages, and CRUD flow.
- Django authentication and authorization.
- HTTP methods, status codes, JSON, and REST conventions.
- DRF serializers, `ModelSerializer`, APIViews, ViewSets, and routers.

## Practical Revision Method

For each topic, follow this cycle:

1. Read or watch the concept briefly.
2. Explain it in your own words.
3. Write a small example without copying.
4. Add it to a mini project.
5. Test the success case and at least one failure case.
6. Record what was confusing and revisit only that part.

## Progress Checklist

- [x] Chapters 1-5: initial learning completed
- [ ] Chapter 6: models, ORM, relationships, and admin revised
- [ ] Chapter 7: CRUD project rebuilt
- [ ] Chapter 8: authentication and permissions practiced
- [ ] Chapter 9: advanced Django features revised
- [x] Chapter 10: basic Notes API rebuilt
- [x] Chapter 11: advanced Blog API completed
- [ ] Chapter 12: Git and GitHub workflow practiced
- [ ] Chapter 13: FastAPI and capstone project completed

## Long-Term Goal

Complete the course by building and documenting projects that demonstrate Python fundamentals, Django web development, database-backed CRUD, authentication, DRF APIs, FastAPI, and deployment-ready backend practices.
