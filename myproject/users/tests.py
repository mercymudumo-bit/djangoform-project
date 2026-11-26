from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class RegisterViewTests(TestCase):
    def setUp(self):
        self.url = reverse('users:register')

    def test_registration_form_is_displayed(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')

    def test_valid_registration_creates_and_logs_in_user(self):
        password = 'CorrectHorseBatteryStaple!245'
        response = self.client.post(
            self.url,
            {
                'username': 'newuser',
                'password1': password,
                'password2': password,
            },
        )

        user = get_user_model().objects.get(username='newuser')
        self.assertRedirects(response, reverse('posts:list'), fetch_redirect_response=False)
        self.assertTrue(user.check_password(password))
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_invalid_registration_does_not_create_user(self):
        response = self.client.post(
            self.url,
            {
                'username': 'newuser',
                'password1': 'first-password',
                'password2': 'different-password',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(get_user_model().objects.count(), 0)
        self.assertTrue(response.context['form'].errors)
