from Tools.demo.sortvisu import distinct
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from django.views import View
from django.views.generic import CreateView, DeleteView

from activities.models import Activity
from discussions.forms import MessageForm, MessageDeleteForm
from discussions.models import Message
from planner.models import ActivityPlan


# Create your views here.

class ActivityMessageCreateView(LoginRequiredMixin, CreateView):
    model=Message
    form_class=MessageForm
    template_name = 'discussions/message_create.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)
        activity_id=kwargs['activity_id']
        self.activity=get_object_or_404(Activity, id=activity_id)

        return super().dispatch(request, *args, **kwargs)


    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.activity = self.activity
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['activity']=self.activity
        return context

    def get_success_url(self):
        url=reverse('activity_details', kwargs={'activity_id':self.activity.id})
        return url

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from django.views import View
from django.views.generic import CreateView

from activities.models import Activity
from discussions.forms import MessageForm
from discussions.models import Message


# Create your views here.

class ActivityPlanMessageCreateView(LoginRequiredMixin, CreateView):
    model=Message
    form_class=MessageForm
    template_name = 'discussions/message_create.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)

        queryset=ActivityPlan.objects.filter(
            Q(owner=self.request.user) |
            Q(visibility=ActivityPlan.VISIBILITY.PUBLIC) |
            (Q(visibility=ActivityPlan.VISIBILITY.SHARED) & Q(shared_with=self.request.user))
        ).distinct()

        self.plan=get_object_or_404(queryset,pk=self.kwargs['plan_id'])

        return super().dispatch(request, *args, **kwargs)


    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.plan = self.plan
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['plan']=self.plan
        return context

    def get_success_url(self):
        url=reverse('plan_details', kwargs={'plan_id':self.plan.id})
        return url

class MessageDeleteView(LoginRequiredMixin, DeleteView):
    model=Message
    template_name = 'discussions/message_delete.html'
    pk_url_kwarg = 'message_id'
    context_object_name = 'message'

    def get_queryset(self):
        queryset=(super().get_queryset().filter(author=self.request.user).
                  filter(
            Q(activity__isnull=False) |
            Q(plan__owner=self.request.user) |
            Q(plan__visibility=ActivityPlan.VISIBILITY.PUBLIC) |
            (Q(plan__visibility=ActivityPlan.VISIBILITY.SHARED) & Q(plan__shared_with=self.request.user))
        ).distinct())

        return queryset

    def get_success_url(self):
        activity_id=self.object.activity_id
        if activity_id:
            url=reverse('activity_details', kwargs={'activity_id':activity_id})
        else:
            url=reverse('plan_details', kwargs={'plan_id':self.object.plan_id})
        return url

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['form']=MessageDeleteForm(instance=self.object)
        return context

