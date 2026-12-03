from django.conf import settings
from django.test import SimpleTestCase
from django.urls import reverse


class ProjectConfigTest(SimpleTestCase):
    def test_settings_loaded(self):
        self.assertTrue(settings.configured)
        self.assertIsNotNone(settings.SECRET_KEY)


class MultiplyAPITest(SimpleTestCase):
    def test_multiply_valid(self):
        response = self.client.get(reverse("multiply"), {"a": 5, "b": 4})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"product": 20.0})

    def test_multiply_missing_param(self):
        response = self.client.get(reverse("multiply"), {"a": 5})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_multiply_invalid_param(self):
        response = self.client.get(reverse("multiply"), {"a": 5, "b": "foo"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_multiply_negative_and_floats(self):
        response = self.client.get(reverse("multiply"), {"a": -2.5, "b": 4})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"product": -10.0})
