from rest_framework import serializers
from .models import Author


# HyperlinkedModelSerializer is like ModelSerializer, but it uses URLs/links to identify objects instead of using only their IDs.

# Hyperlinked = using links/URLs.

class AuthorSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'url', 'name', 'nationality', 'city']
