from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from reviews.models import Review

@shared_task
def send_review_email(review_id):
    try:
        review = Review.objects.get(id=review_id)
    except Review.DoesNotExist:
        return

    owner=review.activity.owner

    if not owner or not owner.email:
        return

    subject = 'Your activity has received a new review!'
    message = (f'Hello {owner.username},'
               f'\nYour activity "{review.activity.name}" has received a new review.'
               f'\nRating: {review.rating}/5'
               f'\nVisit PlanACT to read the review.'
               f'\n\nThink it. Plan it. Do it.'
               f'\nThe PlanACT Team')

    send_mail(subject,
              message,
              from_email=settings.DEFAULT_FROM_EMAIL,
              recipient_list=[owner.email],
              fail_silently=False)