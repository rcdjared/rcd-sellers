from django.contrib import admin
from django.urls import include, path

from apps.users.views import FoundationHomeView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/", include("apps.users.urls")),
    path("", FoundationHomeView.as_view(), name="home"),
]
