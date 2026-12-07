from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker

from activities.models import Activity
from discussions.models import Message

# Create your tests here.
User=get_user_model()

class DiscussionsTests(TestCase):
    def setUp(self):
        self.author=baker.make(User)
        self.another_user=baker.make(User)
        self.activity=baker.make(Activity)
        self.message=baker.make(Message, author=self.author,activity=self.activity)

    def test_non_author_cannot_delete_message(self):
        self.client.force_login(self.another_user)
        response = self.client.post(reverse('message_delete',
                                            kwargs={'message_id':self.message.pk}))

        self.assertEqual(response.status_code,404)
        self.assertTrue(Message.objects.filter(pk=self.message.pk).exists())


