from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse


class ProjectSetupTests(TestCase):
    """Verify registered apps, URLs, templates, static, and media configuration."""

    def test_project_apps_are_registered(self):
        expected_apps = [
            "content",
            "customers",
            "orders",
            "dashboard",
            "payments",
            "contact",
        ]
        for app in expected_apps:
            self.assertIn(app, settings.INSTALLED_APPS)

    def test_template_static_and_media_settings(self):
        self.assertIn(settings.BASE_DIR / "templates", settings.TEMPLATES[0]["DIRS"])
        self.assertTrue(settings.TEMPLATES[0]["APP_DIRS"])
        self.assertEqual(settings.STATIC_URL, "/static/")
        self.assertIn(settings.BASE_DIR / "static", settings.STATICFILES_DIRS)
        self.assertEqual(settings.MEDIA_URL, "/media/")
        self.assertEqual(settings.MEDIA_ROOT, settings.BASE_DIR / "media")
        self.assertIsNotNone(finders.find("css/styles.css"))
        self.assertIsNotNone(finders.find("js/main.js"))

    def test_all_module_routes_render_with_base_template(self):
        route_checks = [
            ("content:home", "content/home.html", "Streamlined customer and order management"),
            ("content:services", "content/services.html", "Services"),
            ("content:pricing", "content/pricing.html", "Pricing"),
            ("customers:index", "customers/index.html", "Customer Accounts"),
            ("orders:index", "orders/index.html", "Assignment Orders"),
            ("dashboard:index", "dashboard/index.html", "Admin Dashboard"),
            ("payments:index", "payments/index.html", "Payments"),
            ("contact:index", "contact/index.html", "Contact Enquiries"),
        ]
        for url_name, template_name, expected_text in route_checks:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "base.html")
                self.assertTemplateUsed(response, template_name)
                self.assertContains(response, expected_text)
                self.assertContains(response, "/static/css/styles.css")
                self.assertContains(response, "/static/js/main.js")
