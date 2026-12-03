from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase, override_settings

from apps.planning.models import Month, Submission
from apps.planning.publications import publication_preview, publish_plan
from apps.planning.services import generate_plan, touch


@override_settings(
    DEBUG=True,
    PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'],
    SHIFTPLANNER_TODAY='2026-10-20',
)
class NextStepsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', verbosity=0)

    def setUp(self):
        self.month = Month.objects.get()
        self.client.force_login(User.objects.get(email='nora.krueger@example.com'))
        self.url = '/?month=' + self.month.date.strftime('%Y-%m')

    def states(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        return [s['done'] for s in response.context['next_steps']]

    def test_planner_steps_follow_plan_and_publication(self):
        self.month.demand_saved = False
        self.month.save(update_fields=['demand_saved'])
        self.assertEqual(self.states(), [False, False, False, False])
        self.month.demand_saved = True
        self.month.save(update_fields=['demand_saved'])
        Submission.objects.update(submitted=True)
        plan = generate_plan(self.month)
        self.assertEqual(self.states()[:2], [True, True])
        self.assertEqual(
            self.states()[2], not plan.assignments.filter(employee__isnull=True).exists()
        )
        user = User.objects.get(email='nora.krueger@example.com')
        publish_plan(self.month, user, publication_preview(self.month)['state'], acknowledge=True)
        self.assertTrue(self.states()[3])
        touch(self.month)
        self.assertEqual(self.states()[1:], [False, False, False])

    def test_employee_open_period_has_direct_entry(self):
        self.client.force_login(User.objects.get(email='ben.fischer@example.com'))
        response = self.client.get(self.url)
        self.assertContains(response, 'Verfügbarkeiten eingeben')
        self.assertContains(response, '/meine-verfuegbarkeiten/?month=')

    def test_unfilled_positions_do_not_block_publication(self):
        Submission.objects.update(submitted=True)
        plan = generate_plan(self.month)
        missing = plan.assignments.filter(employee__isnull=True).count()
        self.assertGreater(missing, 0)
        response = self.client.get(self.url)
        self.assertContains(response, f'{missing} unbesetzt')
        self.assertEqual(
            response.context['next_open_step']['label'], 'Schichtplan veröffentlichen'
        )
        user = User.objects.get(email='nora.krueger@example.com')
        publish_plan(self.month, user, publication_preview(self.month)['state'], acknowledge=True)
        response = self.client.get(self.url)
        self.assertContains(response, f'{missing} unbesetzt')
        self.assertIsNone(response.context['next_open_step'])

    def test_no_plan_does_not_send_planner_to_publication(self):
        response = self.client.get(self.url)
        self.assertContains(response, 'Ausstehend')
        self.assertEqual(response.context['next_open_step']['label'], 'Schichtplan erzeugen')

    def test_demand_explains_minimum_qualification(self):
        response = self.client.get('/bedarf/?month=' + self.month.date.strftime('%Y-%m'))
        self.assertContains(response, 'davon mindestens 1 mit Kassenqualifikation')
        self.assertContains(response, 'data-auto-week')
        self.assertContains(response, 'Anzeigen')
