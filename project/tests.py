from django.conf import settings
from django.test import Client, SimpleTestCase
from django.urls import reverse


class ProjectConfigTest(SimpleTestCase):
    def test_settings_loaded(self):
        self.assertTrue(settings.configured)
        self.assertIsNotNone(settings.SECRET_KEY)


class HealthCheckApiTest(SimpleTestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("health_check")

    def test_health_check_success(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})


class MultiplyApiTest(SimpleTestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("multiply")

    def test_multiply_success(self):
        response = self.client.get(self.url, {"a": "5", "b": "10"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"product": 50.0})

    def test_multiply_negative_and_decimal(self):
        response = self.client.get(self.url, {"a": "-2.5", "b": "4"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"product": -10.0})

        response = self.client.get(self.url, {"a": "1.5", "b": "2.5"})
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(response.json()["product"], 3.75)

    def test_multiply_missing_params(self):
        # Missing both parameters
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        # Missing parameter 'b'
        response = self.client.get(self.url, {"a": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        # Missing parameter 'a'
        response = self.client.get(self.url, {"b": "10"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_multiply_invalid_params(self):
        response = self.client.get(self.url, {"a": "abc", "b": "10"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "5", "b": "xyz"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "", "b": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "nan", "b": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())


class AddApiTest(SimpleTestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("add")

    def test_add_success(self):
        response = self.client.get(self.url, {"a": "5", "b": "10"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"sum": 15.0})

    def test_add_negative_and_decimal(self):
        response = self.client.get(self.url, {"a": "-2.5", "b": "4"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"sum": 1.5})

        response = self.client.get(self.url, {"a": "1.5", "b": "2.5"})
        self.assertEqual(response.status_code, 200)
        self.assertAlmostEqual(response.json()["sum"], 4.0)

    def test_add_missing_params(self):
        # Missing both parameters
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        # Missing parameter 'b'
        response = self.client.get(self.url, {"a": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        # Missing parameter 'a'
        response = self.client.get(self.url, {"b": "10"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_add_invalid_params(self):
        response = self.client.get(self.url, {"a": "abc", "b": "10"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "5", "b": "xyz"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "", "b": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "nan", "b": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

        response = self.client.get(self.url, {"a": "inf", "b": "5"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())
