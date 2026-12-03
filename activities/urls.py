from django.urls import path
from activities import views
from activities.views import ActivityCreateView, ActivityDetailView, ActivityEditView, ActivityDeleteView

urlpatterns = [
    path('',views.ActivityListView.as_view(),name='activities'),
    path('create/',ActivityCreateView.as_view(),name='activity_create'),
    path('edit/<int:activity_id>/',ActivityEditView.as_view(),name='activity_edit'),
    path('details/<int:activity_id>/',ActivityDetailView.as_view(),name='activity_details'),
    path('delete/<int:activity_id>/',ActivityDeleteView.as_view(),name='activity_delete'),
]