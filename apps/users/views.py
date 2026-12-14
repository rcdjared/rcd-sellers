from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import TemplateView

from .forms import EmailAuthenticationForm


class FoundationLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = EmailAuthenticationForm


class FoundationLogoutView(LogoutView):
    pass


class FoundationHomeView(LoginRequiredMixin, TemplateView):
    template_name = "core/home.html"
