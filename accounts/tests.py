from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker

from accounts.forms import ProfileEditForm

User=get_user_model()

# Create your tests here.
class AccountsTests(TestCase):
    def test_user_registration_successful(self):
        data={'username' : 'testusername',
              'email' : 'test@test.com',
              'first_name' : 'test',
              'last_name' : 'testov',
              'password1':'t1e1s1t1p1a1s1s',
              'password2':'t1e1s1t1p1a1s1s'
              }

        response=self.client.post(reverse('register'),data)

        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='testusername').exists())
        self.assertTrue(User.objects.get(username='testusername').check_password(data['password1']))

    def test_profile_requires_login_to_view(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f'{reverse("login")}?next={reverse("profile")}')

    def test_username_is_disabled_when_editing_profile(self):
        self.user=baker.make(User)

        form=ProfileEditForm(instance=self.user)

        self.assertTrue(form.fields['username'].disabled)