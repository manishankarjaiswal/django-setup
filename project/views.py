from django.http import JsonResponse
from django.views import View


class HealthCheckView(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse({"status": "ok"})


class HelloView(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse({"message": "hello"})


health_check = HealthCheckView.as_view()
hello = HelloView.as_view()
