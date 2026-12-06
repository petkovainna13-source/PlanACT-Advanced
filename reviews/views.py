from django.conf import settings
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView, UpdateView, DeleteView

from activities.models import Activity
from planact.mixins import DisabledFieldsMixin
from reviews.forms import ReviewForm, ReviewDeleteForm
from reviews.models import Review
from reviews.tasks import send_review_email

# Create your views here.
class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_create.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)
        activity_id=kwargs['activity_id']
        self.activity=get_object_or_404(Activity, id=activity_id)

        return super().dispatch(request, *args, **kwargs)


    def form_valid(self, form):
        if Review.objects.filter(Q(activity=self.activity) & Q(author=self.request.user)).exists():
            form.add_error(field=None, error='You have already reviewed this activity.')
            return super().form_invalid(form)
        else:
            form.instance.author = self.request.user
            form.instance.activity = self.activity
        response=super().form_valid(form)
        if settings.ENABLE_REVIEW_EMAIL:
            send_review_email.delay_on_commit(self.object.pk)
        return response

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['activity']=self.activity
        return context

    def get_success_url(self):
        url=reverse('activity_details', kwargs={'activity_id':self.activity.id})
        return url

class ReviewEditView(LoginRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_edit.html'
    pk_url_kwarg = 'review_id'
    context_object_name = 'review'

    def get_queryset(self):
        queryset=super().get_queryset().filter(author=self.request.user)
        return queryset

    def get_success_url(self):
        url=reverse('activity_details', kwargs={'activity_id':self.object.activity_id})
        return url

class ReviewDeleteView(LoginRequiredMixin, DeleteView):
    model = Review
    template_name ='reviews/review_delete.html'
    pk_url_kwarg = 'review_id'
    context_object_name = 'review'

    def get_queryset(self):
        queryset=super().get_queryset().filter(author=self.request.user)
        return queryset
    def get_success_url(self):
        url=reverse('activity_details', kwargs={'activity_id':self.object.activity_id})
        return url

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['form']=ReviewDeleteForm(instance=self.object)
        return context

