"""Browserprüfungen für den Monatswechsel."""

from django.contrib.auth.models import User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.core.management import call_command
from django.test import override_settings
from playwright.sync_api import expect, sync_playwright


@override_settings(DEBUG=True, PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class MonthNavigationTests(StaticLiveServerTestCase):
    def setUp(self):
        call_command('seed_demo', verbosity=0)
        self.client.force_login(User.objects.get(email='nora.krueger@example.com'))
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()

    def tearDown(self):
        self.browser.close()
        self.playwright.stop()

    def test_month_selection_and_navigation(self):
        context = self.browser.new_context(viewport={'width': 360, 'height': 800})
        cookie = self.client.cookies['sessionid']
        context.add_cookies(
            [{'name': 'sessionid', 'value': cookie.value, 'url': self.live_server_url}]
        )
        page = context.new_page()
        page.goto(self.live_server_url + '/bedarf/?month=2026-12')
        page.get_by_label('Planungsmonat').select_option('2027-01')
        page.get_by_role('button', name='Anzeigen').click()
        expect(page.get_by_label('Planungsmonat')).to_have_value('2027-01')
        page.get_by_role('link', name='Vorheriger Monat').click()
        expect(page.get_by_label('Planungsmonat')).to_have_value('2026-12')
        page.get_by_role('link', name='Nächster Monat').click()
        expect(page.get_by_label('Planungsmonat')).to_have_value('2027-01')
        context.close()
