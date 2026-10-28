# DRF Book Project

Three standalone Django REST Framework examples using Author & Book models.

## How to run each project

Install dependencies first:
    pip install django djangorestframework

Then cd INTO the project folder and run normally:

    cd serializer_relations
    python manage.py makemigrations
    python manage.py migrate
    python manage.py runserver

Same for the others:
    cd hyperlinked_serializer  -> http://127.0.0.1:8000/authorapi/
    cd nested_serializer       -> http://127.0.0.1:8000/author/ and /book/

## Projects

serializer_relations/   — 5 relation field types (StringRelated, PrimaryKey, Hyperlinked, Slug, HyperlinkedIdentity)
hyperlinked_serializer/ — HyperlinkedModelSerializer with auto url field
nested_serializer/      — BookSerializer embedded inside AuthorSerializer



The main confusing part is that book-detail is not written directly in the urls.py, because Django REST Framework creates it automatically for us when DefaultRouter is used.

In this code:

router = DefaultRouter()

router.register(
    'book',
    views.BookViewSet,
    basename='book'
)

the router.register() means: “Create URLs for my BookViewSet.” The first value, 'book', becomes the main URL part, so the books can be accessed through /book/. The BookViewSet contains the operations for books, such as viewing books, creating books, updating books, and deleting books. The basename='book' gives this group of URLs a base name of book.

Because DefaultRouter automatically creates the URLs, it creates a URL for getting a list of books and another URL for working with one specific book. The automatically generated names are approximately:

book-list
book-detail

So the URLs are:

/book/          → book-list
/book/1/        → book-detail
/book/2/        → book-detail
/book/3/        → book-detail
/student/1 

Here, /book/ means the collection of books, while /book/1/ means one particular book whose ID is 1. The word detail basically means “one specific object's details.”



slug_field='pages mean “When showing the related Book, don't show the Book's ID. Instead, show the value stored in the Book's pages field.”