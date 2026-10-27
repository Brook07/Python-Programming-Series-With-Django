from .models import Author, Book
from rest_framework import serializers


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'pages']


class AuthorSerializer(serializers.ModelSerializer):
    # Nested serializer: full Book objects embedded inside Author response
    writtenby = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'nationality', 'writtenby']
