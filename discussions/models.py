from django.db import models
from django.db.models import Q

from activities.models import Activity
from django.conf import settings
from planner.models import ActivityPlan

# Create your models here.

user=settings.AUTH_USER_MODEL

class Message(models.Model):
    author = models.ForeignKey(user, on_delete=models.SET_NULL,related_name='discussion_messages',null=True)
    activity=models.ForeignKey(Activity, on_delete=models.CASCADE,related_name='messages',null=True,blank=True)
    plan=models.ForeignKey(ActivityPlan, on_delete=models.CASCADE,related_name='messages',null=True,blank=True)
    text=models.TextField(max_length=1000,null=False,blank=False)
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
       constraints=[models.CheckConstraint(condition=(
               (Q(activity__isnull=False) & Q(plan__isnull=True)
                ) |
               (Q(activity__isnull=True) & Q(plan__isnull=False))),
           name='message_has_just_one_target')]

       ordering = ('created_at',)

    def __str__(self):
        return self.text[:50]

