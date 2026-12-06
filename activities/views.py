

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView

from activities.forms import (ActivityCreateForm,
                              ActivityEditForm, ActivityDeleteForm, ActivityFilterForm)
from activities.helpers import filter_activities
from activities.models import Activity
from django.db.models import Avg

from discussions.forms import MessageForm


# Create your views here.

class ActivityListView(ListView):
    model = Activity
    template_name = "activities/activity_view.html"
    context_object_name = "activities"

    def get_queryset(self):
        queryset=super().get_queryset()
        self.form=ActivityFilterForm(self.request.GET or None)

        if self.form.is_valid():

            queryset = filter_activities(queryset, self.form.cleaned_data)
            min_budget = self.form.cleaned_data['min_budget']
            if min_budget is not None:
                queryset = queryset.filter(budget__gte=min_budget)

            sort=self.form.cleaned_data['sort']
            if sort:
                queryset = queryset.order_by(sort)
        elif self.form.is_bound:
            queryset=Activity.objects.none()
        return queryset

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['form']=self.form
        context['has_activities']=Activity.objects.exists()
        return context





class ActivityCreateView(LoginRequiredMixin,CreateView):
    model = Activity
    form_class=ActivityCreateForm
    template_name='activities/activity_create_view.html'
    success_url=reverse_lazy('activities')

    def form_valid(self, form):
        form.instance.owner=self.request.user
        return  super().form_valid(form)



class ActivityEditView(LoginRequiredMixin,UpdateView):
    model = Activity
    form_class=ActivityEditForm
    pk_url_kwarg='activity_id'
    template_name='activities/activity_edit_view.html'
    context_object_name='activity'
    success_url=reverse_lazy('activities')

    def get_queryset(self):
        queryset=super().get_queryset().filter(owner = self.request.user)
        return queryset







class ActivityDetailView(DetailView):
    model = Activity
    pk_url_kwarg = 'activity_id'
    context_object_name='activity'
    template_name='activities/activity_detail_view.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        reviews=self.object.reviews.all().order_by('-created_at')
        avg_rating=reviews.aggregate(average=Avg('rating'))['average']
        count=self.object.reviews.count()

        has_reviewed=False
        user_review=None
        if self.request.user.is_authenticated:
            review=reviews.filter(author=self.request.user).first()
            if review is not None:
                has_reviewed=True
                user_review=review

        context['reviews']=reviews
        context['avg_rating']=avg_rating
        context['count']=count
        context['has_reviewed']=has_reviewed
        context['user_review']=user_review
        context['discussion_messages']=self.object.messages.all()
        context['message_form']= MessageForm()
        context['discussion_create_url']=reverse('activity_message_create',kwargs={'activity_id':self.object.pk})

        return context




class ActivityDeleteView(LoginRequiredMixin,DeleteView):
    model = Activity
    pk_url_kwarg = 'activity_id'
    context_object_name='activity'
    template_name='activities/activity_delete_view.html'
    success_url=reverse_lazy('activities')

    def get_queryset(self):
        queryset = super().get_queryset().filter(owner=self.request.user)
        return queryset

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['form']= ActivityDeleteForm(instance=self.get_object())
        return context


