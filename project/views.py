import math

from django.http import JsonResponse
from django.views import View


class HealthCheckView(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse({"status": "ok"})


class BinaryOperationView(View):
    operation_name = ""

    def calculate(self, a: float, b: float) -> float:
        raise NotImplementedError

    def get(self, request, *args, **kwargs):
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

        result = self.calculate(val_a, val_b)
        return JsonResponse({self.operation_name: result})


class MultiplyView(BinaryOperationView):
    operation_name = "product"

    def calculate(self, a: float, b: float) -> float:
        return a * b


class AddView(BinaryOperationView):
    operation_name = "sum"

    def calculate(self, a: float, b: float) -> float:
        return a + b


health_check = HealthCheckView.as_view()
multiply = MultiplyView.as_view()
add = AddView.as_view()
