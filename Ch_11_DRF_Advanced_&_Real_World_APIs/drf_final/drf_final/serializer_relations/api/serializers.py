from .models import Author, Book
from rest_framework import serializers


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'pages']


class AuthorSerializer(serializers.ModelSerializer):
    # Uncomment ONE at a time to see different relation representations:

    # 1. StringRelatedField — returns __str__ of each related Book
    # book = serializers.StringRelatedField(many=True, read_only=True)

    # 2. PrimaryKeyRelatedField — returns id of each related Book
    # book = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    # 3. HyperlinkedRelatedField — returns URL of each related Book
    # book = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='book-detail')

    # SlugRelatedField is used to show a specific field of a related object instead of showing its ID.

    # 4. SlugRelatedField — returns a specific field of each related Book
    # book = serializers.SlugRelatedField(many=True, read_only=True, slug_field='title')

    class Meta:
        model = Author
        fields = ['id', 'name', 'nationality', 'book']
