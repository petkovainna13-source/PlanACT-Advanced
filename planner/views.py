import random
from pkgutil import get_data

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

from activities.helpers import filter_activities
from activities.models import Activity
from discussions.forms import MessageForm
from planact.mixins import DisabledFieldsMixin
from planner.forms import ActivityPickerForm, ActivityPlanForm, ActivityPlanDeleteForm
from planner.models import ActivityPlan

from django.db.models import Q

# Create your views here.

def random_activity_view(request:HttpRequest):
    activities = Activity.objects.all()
    form=ActivityPickerForm(request.GET or None)
    selected_activity = None
    has_activities=Activity.objects.exists()
    if request.GET.get('pick')=='1' and form.is_valid():
        try:
            activities = filter_activities(activities, form.cleaned_data)
            selected_activity = random.choice(activities)

        except IndexError:
            selected_activity = None

    context = {
        'selected_activity': selected_activity,
        'has_picked': request.GET.get('pick')=="1",
        'form': form,
        'has_activities': has_activities,
    }

    return render(request,template_name="planner/random_activity_view.html",context=context)


class ActivityPlanCreateView(LoginRequiredMixin,CreateView):
    model = ActivityPlan
    form_class = ActivityPlanForm
    template_name = 'planner/plan_create.html'
    success_url = reverse_lazy('my_plans')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user']=self.request.user
        return kwargs

class ActivityPlanListView(LoginRequiredMixin,ListView):
    model = ActivityPlan
    template_name = 'planner/my_plans.html'
    context_object_name='my_plans'

    def get_queryset(self):
        queryset = super().get_queryset().filter(owner=self.request.user)
        return queryset

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        user=self.request.user
        context["shared_plans"]=ActivityPlan.objects.filter(shared_with=user,visibility=ActivityPlan.VISIBILITY.SHARED)
        context['saved_plans']=ActivityPlan.objects.filter(Q(saved_by=user) &
                                                           (
                                                                   Q(visibility=ActivityPlan.VISIBILITY.PUBLIC) |
                                                                   (Q(visibility=ActivityPlan.VISIBILITY.SHARED) &
                                                                    Q(shared_with=user)) |
                                                                   (Q(owner=user)
                                                                    )
                                                           )
                                                           ).distinct()
        return context


class ActivityPlanDetailView(DetailView):
    model = ActivityPlan
    template_name = 'planner/plan_details.html'
    context_object_name='plan'
    pk_url_kwarg='plan_id'

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            queryset=ActivityPlan.objects.filter(visibility=ActivityPlan.VISIBILITY.PUBLIC)
        else:
            queryset=ActivityPlan.objects.filter(Q(visibility=ActivityPlan.VISIBILITY.PUBLIC) |
                                                 Q(owner=self.request.user) |
                                                 (Q(shared_with=self.request.user) &
                                                  Q(visibility=ActivityPlan.VISIBILITY.SHARED)
                                                  )
                                                 ).distinct()
        return queryset

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['discussion_messages']=self.object.messages.all()
        context['message_form']= MessageForm()
        context['discussion_create_url']=reverse('plan_message_create',kwargs={'plan_id':self.object.pk})

        return context

class ActivityPlanEditView(LoginRequiredMixin,UpdateView):
    model = ActivityPlan
    form_class = ActivityPlanForm
    template_name = 'planner/plan_edit.html'
    context_object_name='plan'
    pk_url_kwarg='plan_id'
    success_url = reverse_lazy('my_plans')

    def get_queryset(self):
        queryset=super().get_queryset().filter(owner = self.request.user)
        return queryset

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user']=self.request.user
        return kwargs

class ActivityPlanDeleteView(LoginRequiredMixin,DeleteView):
    model = ActivityPlan
    template_name = 'planner/plan_delete.html'
    context_object_name='plan'
    pk_url_kwarg='plan_id'
    success_url = reverse_lazy('my_plans')

    def get_queryset(self):
        queryset=super().get_queryset().filter(owner = self.request.user)
        return queryset

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['form']=ActivityPlanDeleteForm(instance=self.object)
        return context

class ActivityPlanExploreView(ListView):
    model = ActivityPlan
    template_name = 'planner/explore_plans.html'
    context_object_name='public_plans'

    def get_queryset(self):
        queryset=ActivityPlan.objects.filter(visibility=ActivityPlan.VISIBILITY.PUBLIC).order_by('date')
        return queryset

class ActivityPlanSaveView(LoginRequiredMixin,View):
    def post(self,request,plan_id):
        user=self.request.user
        queryset=ActivityPlan.objects.filter(Q(visibility=ActivityPlan.VISIBILITY.PUBLIC) |
                                             (Q(visibility=ActivityPlan.VISIBILITY.SHARED) & Q(shared_with=user)
                                              )
                                             ).exclude(Q(owner=user)).distinct()
        plan=get_object_or_404(queryset,pk=plan_id)

        if plan.saved_by.filter(pk=user.pk).exists():
            plan.saved_by.remove(user)
        else:
            plan.saved_by.add(user)

        return redirect('plan_details',plan_id=plan.pk)