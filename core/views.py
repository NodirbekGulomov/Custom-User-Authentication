from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.base import TemplateView
from django.views.generic.edit import CreateView, UpdateView
from django.views.generic.detail import DetailView
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin

from core.forms import CustomUserCreationForm, UserProfileForm

User = get_user_model()


# Create your views here.
class Home(TemplateView):
    template_name = "index.html"


class UserSignupView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy("login")


class UserProfilView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "profile.html"
    context_object_name = "profile_user"

    def get_object(self, queryset=None):
        return self.request.user


class PrifileUpdateView(LoginRequiredMixin, UpdateView):
    form_class = UserProfileForm
    template_name = "profile_edit.html"
    success_url = reverse_lazy("profile-detail")

    def get_object(self, queryset=None):
        return self.request.user
