from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import Q

from activities.models import Activity
from planact import settings


# Create your models here.
class Review(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,null=True,related_name='reviews')
    activity=models.ForeignKey(Activity,on_delete=models.CASCADE,related_name='reviews')
    rating=models.PositiveSmallIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)],null=False,blank=False)
    comment=models.TextField(max_length=1000,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['author','activity'], name='unique_review_per_user_activity'),
                       models.CheckConstraint(condition=(Q(rating__gte=1) & Q(rating__lte=5)),
                                              name='rating_btw_1_and_5')]

    def __str__(self):
        return f"{self.activity.name} - {self.rating}/5)"