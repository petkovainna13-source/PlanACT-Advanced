from django.urls import path
from django.views import View

from planner import views
from planner.views import ActivityPlanCreateView, ActivityPlanListView, ActivityPlanDetailView, ActivityPlanEditView, \
    ActivityPlanDeleteView, ActivityPlanExploreView, ActivityPlanSaveView

urlpatterns = [
    path('',views.random_activity_view,name='random_activity'),
    path('plans/',ActivityPlanListView.as_view(),name='my_plans'),
    path('plans/create',ActivityPlanCreateView.as_view(),name='plan_create'),
    path('plans/<int:plan_id>', ActivityPlanDetailView.as_view(), name='plan_details'),
    path('plans/<int:plan_id>/edit/', ActivityPlanEditView.as_view(), name='plan_edit'),
    path('plans/<int:plan_id>/delete/', ActivityPlanDeleteView.as_view(), name='plan_delete'),
    path('plans/explore/', ActivityPlanExploreView.as_view(), name='plan_explore'),
    path('plans/<int:plan_id>/save/', ActivityPlanSaveView.as_view(), name='plan_save'),
]