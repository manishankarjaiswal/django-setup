import math

from django.http import JsonResponse


def health_check(request):
    return JsonResponse({"status": "ok"})


def multiply(request):
    a = request.GET.get("a")
    b = request.GET.get("b")

    if a is None or b is None:
        return JsonResponse(
            {"error": "Missing required query parameters 'a' and 'b'."},
            status=400,
        )

    try:
        val_a = float(a)
        val_b = float(b)
        if not (math.isfinite(val_a) and math.isfinite(val_b)):
            raise ValueError
    except ValueError:
        return JsonResponse(
            {"error": "Parameters 'a' and 'b' must be valid numbers."},
            status=400,
        )

    return JsonResponse({"product": val_a * val_b})
