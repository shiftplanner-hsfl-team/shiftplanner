"""Prüft Singular und Plural bei gezählten Positionen und Schichten (DEF-06)."""

from django.contrib.auth.models import User
from django.core.management import call_command
from django.template.loader import render_to_string
from django.test import SimpleTestCase, TestCase, override_settings

from apps.planning.models import Assignment, Plan


class CountTextTests(SimpleTestCase):
    def test_position_and_shift_counts_for_zero_one_and_two(self):
        for count in (0, 1, 2):
            with self.subTest(count=count):
                context = {
                    'month_value': '2026-11',
                    'plan': object(),
                    'unfilled_count': count,
                    'slot_count': count,
                    'readiness': {'positions': count, 'submitted': count, 'employees': 2},
                }
                position = 'Position' if count == 1 else 'Positionen'
                verb = 'ist' if count == 1 else 'sind'
                shift = 'Schicht' if count == 1 else 'Schichten'
                self.assertIn(
                    f'{count} {position}', render_to_string('planning/plan.html', context)
                )
                self.assertIn(
                    f'{count} {position} {verb} unbesetzt.',
                    render_to_string('planning/unfilled.html', context),
                )
                self.assertIn(
                    f'{count} benötigte {position}',
                    render_to_string('planning/generate.html', context),
                )
                self.assertIn(
                    f'{count} {shift}', render_to_string('planning/dashboard.html', context)
                )
                if count:
                    remains = 'bleibt' if count == 1 else 'bleiben'
                    self.assertIn(
                        f'{count} {position} {remains} unbesetzt.',
                        render_to_string('planning/publish.html', context),
                    )


@override_settings(
    DEBUG=True,
    PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'],
    SHIFTPLANNER_TODAY='2026-10-29',
)
class OneUnfilledPositionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', verbosity=0)

    def test_single_unfilled_position_on_plan_list_and_publication(self):
        self.client.force_login(User.objects.get(email='nora.krueger@example.com'))
        response = self.client.post(
            '/plan/erzeugen/?month=2026-11',
            {'month': '2026-11', 'confirm_incomplete': 'yes'},
        )
        self.assertEqual(response.status_code, 302)
        plan = Plan.objects.get(month__date='2026-11-01')
        missing = Assignment.objects.filter(plan=plan, employee__isnull=True)
        keep = missing.first()
        self.assertIsNotNone(keep)
        missing.exclude(pk=keep.pk).delete()
        self.assertEqual(Assignment.objects.filter(plan=plan, employee__isnull=True).count(), 1)
        for path, expected in (
            ('/plan/', '1 Position</strong>'),
            ('/plan/unbesetzt/', '1 Position ist unbesetzt.'),
            ('/plan/veroeffentlichen/', '1 Position bleibt unbesetzt.'),
        ):
            with self.subTest(path=path):
                response = self.client.get(path, {'month': '2026-11'})
                self.assertContains(response, expected)
                self.assertNotContains(response, '1 Positionen')
