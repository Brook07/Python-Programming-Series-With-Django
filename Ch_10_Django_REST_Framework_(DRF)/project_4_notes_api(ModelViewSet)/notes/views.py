from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Note
from .serializers import NoteSerializer


class NoteViewSet(viewsets.ViewSet):
	# A ViewSet groups related actions in one class. It does not provide CRUD
	# behavior automatically, so each action is implemented below.

	def list(self, request):
		# GET /notes-viewset/ maps to list().
		serializer = NoteSerializer(Note.objects.all(), many=True)
		return Response(serializer.data)

	def create(self, request):
		# POST /notes-viewset/ maps to create().
		serializer = NoteSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data, status=status.HTTP_201_CREATED)

	def retrieve(self, request, pk=None):
		# GET /notes-viewset/<id>/ maps to retrieve().
		try:
			note = Note.objects.get(pk=pk)
		except Note.DoesNotExist:
			return Response(status=status.HTTP_404_NOT_FOUND)

		serializer = NoteSerializer(note)
		return Response(serializer.data)

	def update(self, request, pk=None):
		# PUT /notes-viewset/<id>/ maps to update().
		try:
			note = Note.objects.get(pk=pk)
		except Note.DoesNotExist:
			return Response(status=status.HTTP_404_NOT_FOUND)

		serializer = NoteSerializer(note, data=request.data)
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data)

	def partial_update(self, request, pk=None):
		# PATCH /notes-viewset/<id>/ maps to partial_update().
		try:
			note = Note.objects.get(pk=pk)
		except Note.DoesNotExist:
			return Response(status=status.HTTP_404_NOT_FOUND)

		serializer = NoteSerializer(note, data=request.data, partial=True)
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data)

	def destroy(self, request, pk=None):
		# DELETE /notes-viewset/<id>/ maps to destroy().
		try:
			note = Note.objects.get(pk=pk)
		except Note.DoesNotExist:
			return Response(status=status.HTTP_404_NOT_FOUND)

		note.delete()
		return Response(status=status.HTTP_204_NO_CONTENT)


class NoteModelViewSet(viewsets.ModelViewSet):
	# ModelViewSet combines the standard CRUD actions with a model-backed
	# serializer, so no list/create/retrieve/update/delete methods are needed.
	queryset = Note.objects.all()
	serializer_class = NoteSerializer
