from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker
from rest_framework.test import APITestCase

from activities.models import Activity
from discussions.models import Message
from planner.models import ActivityPlan

# Create your tests here.
User=get_user_model()

class APITests(APITestCase):
    def setUp(self):
        self.user = baker.make(User)
        self.activity = baker.make(Activity)

        self.message = baker.make(Message,author=self.user,activity=self.activity)

    def test_activity_messages_api_is_public(self):
        response=self.client.get(reverse('api_activity_messages',
                                         kwargs={'activity_id': self.activity.pk}))

        self.assertEqual(response.status_code,200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['text'], self.message.text)

    def test_private_plan_messages_cannot_be_accessed_by_unauthorized_user(self):
        self.private_plan=baker.make(ActivityPlan,visibility=ActivityPlan.VISIBILITY.PRIVATE)
        self.message=baker.make(Message,
                                plan=self.private_plan,
                                activity=None)
        self.another_user=baker.make(User)
        self.client.force_authenticate(user=self.another_user)

        response = self.client.get(reverse('api_plan_messages',
                                         kwargs={'plan_id': self.private_plan.pk}))

        self.assertEqual(response.status_code,404)