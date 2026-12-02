from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

from accounts.forms import AppUserCreationForm, ProfileEditForm


# Create your views here.
class RegisterView(CreateView):
    form_class = AppUserCreationForm
    template_name = 'accounts/register.html'
    success_url =reverse_lazy('login')

class AppLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

class AppLogoutView(LogoutView):
    next_page = reverse_lazy('activities')

class ProfileView(LoginRequiredMixin,DetailView):
    template_name = 'accounts/profile.html'
    context_object_name = 'profile'

    def get_object(self):
        return self.request.user

class ProfileEditView(LoginRequiredMixin,UpdateView):
    form_class=ProfileEditForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user