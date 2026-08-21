# Framework

A **framework** is a pre-designed software structure that provides **reusable classes, functions, libraries, tools, and rules** for developing applications.

It provides a basic structure so that developers do not have to build everything from scratch.

> **Example:** Django is a Python web framework used to develop web applications and backend systems.

---

## Why Use a Framework?

Frameworks are used because they provide several advantages:

1. **Collection of Tools**

   * Provides built-in libraries, functions, classes, and utilities required for development.

2. **No Need to Start from Scratch**

   * Provides a predefined structure and commonly required functionality.

3. **Saves Development Time**

   * Developers can reuse existing components instead of implementing everything themselves.

4. **Improves Productivity**

   * Developers can focus on application-specific features rather than basic infrastructure.

5. **Clean and Organized Code**

   * Frameworks provide standard project structures and coding conventions.

6. **Code Reusability**

   * Common components and functions can be reused throughout the application.

7. **Testing**

   * Many frameworks provide built-in tools and structures for writing and running tests.

8. **Debugging and Maintenance**

   * Standardized project structures make errors easier to locate and applications easier to maintain.

---

## Examples of Web Frameworks

| Framework                | Programming Language | Common Use                          |
| ------------------------ | -------------------- | ----------------------------------- |
| **Django**               | Python               | Web applications and REST APIs      |
| **Laravel**              | PHP                  | Web applications                    |
| **Spring / Spring Boot** | Java                 | Enterprise and backend applications |
| **Express.js**           | JavaScript           | Backend and API development         |
| **Ruby on Rails**        | Ruby                 | Web applications                    |

---

# Django

**Django** is a high-level **Python web framework** used to develop web applications quickly and securely.

Django follows the **MVT architecture**.

## MVT Architecture

**MVT = Model + View + Template**

```text
                 Django
                   |
          ┌────────┼────────┐
          ↓        ↓        ↓
        Model     View    Template
          ↓        ↓        ↓
      Database   Logic      UI
```

---

## 1. Model

The **Model** represents the **data and database structure** of an application.

It defines how data is stored and how different data items are related.

### Example

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
```

Here, `Student` represents data that will be stored in the database.

### Main Responsibility

```text
Model → Handles Data and Database
```

---

## 2. View

The **View** contains the **application logic**.

It receives a request, processes it, communicates with the Model when necessary, and returns a response.

### Basic Flow

```text
User Request
     ↓
    View
     ↓
   Model
     ↓
 Database
     ↓
    View
     ↓
  Response
```

### Main Responsibility

```text
View → Handles Application Logic
```

---

## 3. Template

The **Template** represents the **presentation/UI layer**.

It usually contains HTML along with Django Template Language.

### Example

```html
<h1>Welcome {{ name }}</h1>
```

The template is responsible for displaying information to the user.

### Main Responsibility

```text
Template → Handles User Interface
```

---

# MVT Example

Suppose we are developing a student management website.

A user requests:

```text
/students/
```

The request follows this flow:

```text
             User
               |
               | Request
               ↓
              URL
               |
               ↓
             View
               |
               ↓
             Model
               |
               ↓
           Database
               |
               ↓
             View
               |
               ↓
           Template
               |
               ↓
             HTML
               |
               ↓
             User
```

### In Simple Terms

| Component    | Responsibility                  |
| ------------ | ------------------------------- |
| **Model**    | What data do we have?           |
| **View**     | What should the application do? |
| **Template** | What should the user see?       |

---

# Framework vs Library

A **framework** and a **library** are not exactly the same.

### Library

In a library, **your code calls the library** when you need it.

```text
Your Code
    |
    ↓
Library
    |
    ↓
Result
```

### Framework

In a framework, the **framework controls the overall application flow** and calls your code when required.

```text
Framework
    |
    ↓
Your Code
    |
    ↓
Result
```

This concept is known as **Inversion of Control (IoC)**.

> **Library:** You call it.
> **Framework:** It calls your code.
