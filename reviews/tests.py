from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker

from activities.models import Activity
from reviews.forms import ReviewForm
from reviews.models import Review

User=get_user_model()
# Create your tests here.

class ReviewTests(TestCase):

    def test_invalid_rating_gets_rejected(self):
        data = {
            'rating': 6,
            'comment': 'A wonderful activity!',
        }

        form = ReviewForm(data)

        self.assertFalse(form.is_valid())
        self.assertIn("rating", form.errors)

    def test_cannot_make_duplicate_reviews(self):
        self.user=baker.make(User)
        self.activity=baker.make(Activity)
        self.review=baker.make(Review, activity=self.activity, author=self.user,rating=3)
        self.client.force_login(self.user)

        data = {
            'rating': 4,
            'comment': 'My second review of this activity.',
        }

        response = self.client.post(
            reverse('review_create',
                    kwargs={'activity_id': self.activity.pk}),data)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            Review.objects.filter(author=self.user, activity=self.activity).count(), 1)
        self.assertContains(response, 'You have already reviewed this activity.')