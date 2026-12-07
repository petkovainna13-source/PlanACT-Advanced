from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker

from activities.models import Activity

# Create your tests here.
User=get_user_model()

class ActivityTests(TestCase):
    def setUp(self):
        self.activity = baker.make('activities.Activity')

    def test_get_activities(self):
        response = self.client.get(reverse('activities'))

        self.assertEqual(response.status_code,200)
        self.assertContains(response,self.activity.name)

    def test_authenticated_user_can_create_activity(self):
        self.user = baker.make(User)
        self.category = baker.make('categories.Category')
        self.vibe = baker.make('vibes.Vibe')

        self.client.force_login(user=self.user)

        data={
            'name': 'Weekend hiking',
            'description': 'Hiking in the mountains',
            'budget': '25.00',
            'environment': 'Outdoors',
            'distance': '15.00',
            'location': 'Sofia',
            'pet_friendly': 'True',
            'category': self.category.pk,
            'vibes': [self.vibe.pk],
        }

        response = self.client.post(reverse('activity_create'),data)

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Activity.objects.filter(name=data['name']).exists())

        activity = Activity.objects.get(name=data['name'])
        self.assertEqual(activity.owner, self.user)

    def test_owner_can_edit_activity(self):
        self.user = baker.make(User)
        self.activity.owner = self.user
        self.activity.save()
        self.vibe=baker.make('vibes.Vibe')

        self.client.force_login(user=self.user)

        data={
            'name': 'Another Weekend hiking',
            'description': 'Hiking in the mountains',
            'budget': '25.00',
            'environment': 'Outdoors',
            'distance': '15.00',
            'location': 'Sofia',
            'pet_friendly': 'True',
            'category': self.activity.category.pk,
            'vibes': [self.vibe.pk],
        }

        response = self.client.post(reverse('activity_edit',
                                            kwargs={'activity_id': self.activity.pk}),data)

        self.assertEqual(response.status_code, 302)

        self.activity.refresh_from_db()

        self.assertEqual(self.activity.name, data['name'])
        self.assertEqual(self.activity.owner, self.user)

    def test_non_owner_cannot_delete_activity(self):
        self.owner = baker.make(User)
        self.user = baker.make(User)

        self.activity.owner = self.owner
        self.activity.save()
        self.client.force_login(user=self.user)

        response=self.client.post(reverse('activity_delete',
                                          kwargs={'activity_id': self.activity.pk}))

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Activity.objects.filter(pk=self.activity.pk).exists())


