
from django.db import models
from django.db.models import ManyToManyField

from activities.models import Activity
from planact import settings


# Create your models here.
class ActivityPlan(models.Model):
    class VISIBILITY(models.TextChoices):
        PUBLIC='public','Public'
        SHARED='shared','Shared'
        PRIVATE='private','Private'

    title = models.CharField(max_length=100)
    date = models.DateField(null=False,blank=False)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='activity_plans')
    activities=ManyToManyField(Activity,related_name='plans')
    visibility=models.CharField(choices=VISIBILITY,default=VISIBILITY.PRIVATE,null=False,blank=False,max_length=10)
    shared_with=models.ManyToManyField(settings.AUTH_USER_MODEL,related_name='shared_plans',blank=True)
    saved_by=models.ManyToManyField(settings.AUTH_USER_MODEL,related_name='saved_plans',blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def saved_count(self):
        return self.saved_by.count()

    @property
    def total_budget(self):
        return sum(a.budget for a in self.activities.all())


