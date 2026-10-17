from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Post

User = get_user_model()


class BlogApiTests(APITestCase):
    def setUp(self):
        self.author = User.objects.create_user(username='author', password='test-pass-123')
        self.other_user = User.objects.create_user(username='other', password='test-pass-123')
        self.category = Category.objects.create(name='Python')
        self.post = Post.objects.create(
            title='DRF filtering',
            content='Learn filtering and search.',
            author=self.author,
            category=self.category,
        )

    def authenticate(self, user):
        self.client.force_authenticate(user=user)

    def test_registration_creates_user(self):
        response = self.client.post('/api/register/', {
            'username': 'new-user',
            'email': 'new@example.com',
            'password': 'strong-pass-123',
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='new-user').exists())

    def test_post_list_is_paginated_and_nested(self):
        response = self.client.get('/api/posts/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['author']['username'], 'author')
        self.assertEqual(response.data['results'][0]['category']['name'], 'Python')

    def test_create_links_post_to_authenticated_user(self):
        self.authenticate(self.author)
        response = self.client.post('/api/posts/', {
            'title': 'New post',
            'content': 'Post body',
            'category_id': self.category.id,
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['author']['id'], self.author.id)
        self.assertEqual(Post.objects.get(id=response.data['id']).author, self.author)

    def test_other_user_cannot_edit_post(self):
        self.authenticate(self.other_user)
        response = self.client.patch('/api/posts/{}/'.format(self.post.id), {
            'title': 'Changed title',
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_search_and_category_filter_work(self):
        response = self.client.get('/api/posts/?search=filtering&category={}'.format(self.category.id))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
