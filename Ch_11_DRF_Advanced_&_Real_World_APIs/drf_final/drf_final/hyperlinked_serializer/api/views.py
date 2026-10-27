from .serializers import AuthorSerializer
from .models import Author
from rest_framework import viewsets

class AuthorModelViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
