from rest_framework import status
from rest_framework.test import APITestCase

from .models import Note


class NoteApiTests(APITestCase):
	def test_create_and_list_notes(self):
		response = self.client.post('/notes/', {
			'title': 'First note',
			'content': 'Learn ViewSets.',
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(self.client.get('/notes/').data[0]['title'], 'First note')

	def test_patch_and_delete_note(self):
		note = Note.objects.create(title='Draft', content='Old content')

		patch_response = self.client.patch(f'/notes/{note.id}/', {
			'content': 'Updated content',
		}, format='json')
		delete_response = self.client.delete(f'/notes/{note.id}/')

		self.assertEqual(patch_response.status_code, status.HTTP_200_OK)
		self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

	def test_missing_note_returns_404(self):
		response = self.client.get('/notes/999/')

		self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
