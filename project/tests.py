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


class HelloApiTest(SimpleTestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("hello")

    def test_hello_success(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "hello"})
