from django.http import JsonResponse
from django.views import View


def health_check(request):
    return JsonResponse({"status": "ok"})


class MultiplyView(View):
    def get(self, request, *args, **kwargs):
        try:
            a = float(request.GET.get("a"))
            b = float(request.GET.get("b"))
            return JsonResponse({"product": a * b})
        except (TypeError, ValueError):
            return JsonResponse(
                {"error": "Parameters 'a' and 'b' must be valid numbers."},
                status=400,
            )
