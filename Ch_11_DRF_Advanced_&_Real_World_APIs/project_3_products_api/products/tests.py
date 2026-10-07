from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductApiTests(APITestCase):
	def test_create_and_list_products(self):
		response = self.client.post('/products/', {
			'name': 'Notebook',
			'price': '4.99',
			'stock': 10,
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(self.client.get('/products/').data[0]['name'], 'Notebook')

	def test_update_and_delete_product(self):
		product = Product.objects.create(name='Pen', price='1.50', stock=20)

		update_response = self.client.put(f'/products/{product.id}/', {
			'name': 'Blue Pen',
			'price': '1.75',
			'stock': 15,
		}, format='json')
		delete_response = self.client.delete(f'/products/{product.id}/')

		self.assertEqual(update_response.status_code, status.HTTP_200_OK)
		self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

	def test_missing_product_returns_404(self):
		response = self.client.get('/products/999/')

		self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
