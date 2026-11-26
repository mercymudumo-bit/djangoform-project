from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostNewViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='author', password='test-password')
        self.client.force_login(self.user)
        self.url = reverse('posts:new-post')

    def test_get_displays_empty_form(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_bound)

    def test_invalid_post_keeps_validation_errors(self):
        response = self.client.post(self.url, {})

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].is_bound)
        self.assertIn('title', response.context['form'].errors)

    def test_valid_post_saves_and_redirects(self):
        response = self.client.post(
            self.url,
            {'title': 'Test post', 'body': 'Post body', 'slug': 'test-post'},
        )

        self.assertRedirects(response, reverse('posts:list'))
        post = Post.objects.get(slug='test-post')
        self.assertEqual(post.author, self.user)

    def test_anonymous_user_can_create_post_without_author(self):
        self.client.logout()

        response = self.client.post(
            self.url,
            {'title': 'Anonymous post', 'body': 'Post body', 'slug': 'anonymous-post'},
        )

        self.assertRedirects(response, reverse('posts:list'))
        post = Post.objects.get(slug='anonymous-post')
        self.assertIsNone(post.author)
