from discussions import views
from django.urls import path

urlpatterns = [
    path('activity/<int:activity_id>/create/',views.ActivityMessageCreateView.as_view(),name='activity_message_create'),
    path('plan/<int:plan_id>/create/',views.ActivityPlanMessageCreateView.as_view(),name='plan_message_create'),
    path('delete/<int:message_id>/', views.MessageDeleteView.as_view(), name='message_delete'),
]