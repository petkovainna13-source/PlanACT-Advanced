from django.urls import path

from reviews.views import ReviewCreateView, ReviewEditView, ReviewDeleteView

urlpatterns = [
    path('create/<int:activity_id>/',ReviewCreateView.as_view(),name='review_create'),
    path('edit/<int:review_id>/',ReviewEditView.as_view(),name='review_edit'),
    path('delete/<int:review_id>/',ReviewDeleteView.as_view(),name='review_delete'),

]
