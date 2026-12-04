"""URL configuration for project."""

from django.contrib import admin
from django.urls import path

from project.views import HealthCheckView, HelloView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", HealthCheckView.as_view(), name="health_check"),
    path("hello/", HelloView.as_view(), name="hello"),
]
