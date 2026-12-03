from multiprocessing import context

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView

from activities.forms import (ActivityCreateForm, ActivityCreateForm,
                              ActivityEditForm, ActivityDeleteForm, ActivityFilterForm)
from activities.helpers import filter_activities
from activities.models import Activity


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



# def activity_view(request:HttpRequest):
#     has_activities=Activity.objects.exists()
#     activities=Activity.objects.all()
#     form=ActivityFilterForm(request.GET or None)
#
#     if form.is_valid():
#         activities = filter_activities(activities, form.cleaned_data)
#
#         min_budget = form.cleaned_data['min_budget']
#         if min_budget is not None:
#             activities = activities.filter(budget__gte=min_budget)
#
#         sort=form.cleaned_data['sort']
#         if sort:
#             activities = activities.order_by(sort)
#     elif form.is_bound:
#         activities=Activity.objects.none()
#
#
#     context={'activities': activities,
#              'form':form,
#              'has_activities':has_activities,}
#     return render(request= request,
#                   template_name="activities/activity_view.html",
#                   context=context)

class ActivityCreateView(LoginRequiredMixin,CreateView):
    model = Activity
    form_class=ActivityCreateForm
    template_name='activities/activity_create_view.html'
    success_url=reverse_lazy('activities')

    def form_valid(self, form):
        form.instance.owner=self.request.user
        return  super().form_valid(form)

# def activity_create_view(request:HttpRequest):
#     form=ActivityCreateForm(request.POST or None,request.FILES or None)
#     if form.is_valid():
#         form.save()
#         return redirect('activities')
#     context={'form':form}
#     return render(request=request,
#                   template_name='activities/activity_create_view.html',
#                   context=context
#                   )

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





# def activity_edit_view(request:HttpRequest, activity_id):
#     activity=get_object_or_404(Activity,id=activity_id)
#     form=ActivityEditForm(request.POST or None,request.FILES or None,instance=activity)
#     if form.is_valid():
#         form.save()
#         return redirect('activities')
#     context={'form':form}
#     return render(request=request,
#                   template_name='activities/activity_edit_view.html',
#                   context=context)

class ActivityDetailView(DetailView):
    model = Activity
    pk_url_kwarg = 'activity_id'
    context_object_name='activity'
    template_name='activities/activity_detail_view.html'

# def activity_detail_view(request:HttpRequest, activity_id):
#     activity=get_object_or_404(Activity, id=activity_id)
#     context={'activity': activity}
#     return render(request=request,
#                   template_name='activities/activity_detail_view.html',
#                   context=context)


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


# def activity_delete_view(request:HttpRequest, activity_id):
#     activity=get_object_or_404(Activity,id=activity_id)
#     form=ActivityDeleteForm(instance=activity)
#     if request.method=='POST':
#         activity.delete()
#         return redirect('activities')
#     context={'form':form,
#                'activity':activity}
#     return render(request=request,
#                   template_name='activities/activity_delete_view.html',
#                   context=context)