"""Akzeptanztests für die browserunabhängige Monatsauswahl."""

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase, override_settings


@override_settings(DEBUG=True)
class MonthSelectionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', verbosity=0)

    def test_month_selection_for_planner_and_employee(self):
        for email, path in [
            ('nora.krueger@example.com', '/bedarf/'),
            ('lea.meyer@example.com', '/mein-schichtplan/'),
        ]:
            with self.subTest(path=path):
                self.client.force_login(User.objects.get(email=email))
                response = self.client.get(path, {'month': '2026-11'})
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, 'type="month"')
                self.assertContains(
                    response, '<option value="2026-11" selected>November 2026</option>'
                )
                self.assertContains(response, '?month=2026-10')
                self.assertContains(response, '?month=2026-12')
