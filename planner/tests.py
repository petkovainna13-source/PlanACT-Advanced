import datetime

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from model_bakery import baker

from activities.models import Activity
from planner.forms import ActivityPlanForm
from planner.models import ActivityPlan
from datetime import date, timedelta

# Create your tests here.
User=get_user_model()

class PlannerTests(TestCase):

    def setUp(self):
        self.owner=baker.make(User)
        self.activity_plan=baker.make(ActivityPlan,
                                      owner=self.owner,
                                      visibility=ActivityPlan.VISIBILITY.PUBLIC,
                                      date=date.today() + timedelta(days=1))

    def test_public_plan_is_accessible_by_unauthenticated_user(self):
        response = self.client.get(reverse('plan_details',
                                           kwargs={'plan_id': self.activity_plan.pk}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.activity_plan.title)

    def test_private_plan_is_protected_from_other_users_to_access(self):
        self.activity_plan.visibility=ActivityPlan.VISIBILITY.PRIVATE
        self.activity_plan.save()
        another_user=baker.make(User)
        self.client.force_login(another_user)

        response = self.client.get(reverse('plan_details',
                                           kwargs={'plan_id': self.activity_plan.pk}))

        self.assertEqual(response.status_code, 404)

    def test_plan_date_cannot_be_in_the_past(self):
        self.activity=baker.make(Activity)

        data = {
            'title': 'Weekend adventure',
            'date': timezone.localdate() - timedelta(days=1),
            'activities': [self.activity.pk],
            'visibility': ActivityPlan.VISIBILITY.PRIVATE,
            'shared_with': [],
        }

        form=ActivityPlanForm(data=data,user=self.owner)

        self.assertFalse(form.is_valid())
        self.assertIn("date", form.errors)

