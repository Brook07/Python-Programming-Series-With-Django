from rest_framework import status
from rest_framework.test import APITestCase

from .models import Book


class BookApiTests(APITestCase):
	def test_create_and_list_books(self):
		response = self.client.post('/books/', {
			'title': 'Dune',
			'author': 'Frank Herbert',
			'price': '12.50',
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(self.client.get('/books/').data[0]['title'], 'Dune')

	def test_missing_book_returns_404(self):
		response = self.client.get('/books/999/')

		self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

	def test_delete_book(self):
		book = Book.objects.create(
			title='Dune', author='Frank Herbert', price='12.50'
		)

		response = self.client.delete(f'/books/{book.id}/')

		self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
		self.assertFalse(Book.objects.filter(id=book.id).exists())
