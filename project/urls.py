"""URL configuration for project."""

from django.contrib import admin
from django.urls import path

from project.views import AddView, HealthCheckView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", HealthCheckView.as_view(), name="health_check"),
    path("add/", AddView.as_view(), name="add"),
]
