from rest_framework import viewsets

from .models import Note
from .serializers import NoteSerializer


class NoteViewSet(viewsets.ModelViewSet):
	# A ViewSet groups related endpoint actions in one class instead of using
	# a separate view function or class for each HTTP method.
	queryset = Note.objects.all()
	serializer_class = NoteSerializer

	# ModelViewSet provides the standard CRUD actions automatically:
	# list, create, retrieve, update, partial_update, and destroy.
	# The serializer validates incoming data before create/update operations.
