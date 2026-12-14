from django.urls import path

from .views import FoundationLoginView, FoundationLogoutView


app_name = "users"

urlpatterns = [
    path("login/", FoundationLoginView.as_view(), name="login"),
    path("logout/", FoundationLogoutView.as_view(), name="logout"),
]
