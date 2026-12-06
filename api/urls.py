from django.urls import path

from api.views import ActivityMessageAPIView, ActivityPlanMessageAPIView

urlpatterns = [
    path('activities/<int:activity_id>/messages/',ActivityMessageAPIView.as_view(),name='api_activity_messages'),
    path('plans/<int:plan_id>/messages/', ActivityPlanMessageAPIView.as_view(), name='api_plan_messages'),
]
