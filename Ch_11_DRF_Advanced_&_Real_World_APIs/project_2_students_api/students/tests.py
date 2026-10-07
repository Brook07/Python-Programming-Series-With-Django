from rest_framework import status
from rest_framework.test import APITestCase

from .models import Student


class StudentApiTests(APITestCase):
	def test_create_and_list_students(self):
		response = self.client.post('/students/', {
			'name': 'Ada Lovelace',
			'email': 'ada@example.com',
			'age': 28,
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(self.client.get('/students/').data[0]['name'], 'Ada Lovelace')

	def test_update_and_delete_student(self):
		student = Student.objects.create(
			name='Alan Turing', email='alan@example.com', age=30
		)

		update_response = self.client.put(f'/students/{student.id}/', {
			'name': 'Alan Turing',
			'email': 'alan@example.com',
			'age': 31,
		}, format='json')
		delete_response = self.client.delete(f'/students/{student.id}/')

		self.assertEqual(update_response.status_code, status.HTTP_200_OK)
		self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

	def test_missing_student_returns_404(self):
		response = self.client.get('/students/999/')

		self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
