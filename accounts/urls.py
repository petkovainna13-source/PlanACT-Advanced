
from django.urls import path

from accounts.views import RegisterView, AppLoginView, AppLogoutView, ProfileView

urlpatterns = [
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',AppLoginView.as_view(),name='login'),
    path('logout/',AppLogoutView.as_view(),name='logout'),
    path('profile/',ProfileView.as_view(),name='profile'),
]
