"""Browser checks for week navigation and unsaved form entries."""

from django.contrib.auth.models import User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.core.management import call_command
from django.test import override_settings
from playwright.sync_api import expect, sync_playwright


@override_settings(
    DEBUG=True,
    PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'],
    SHIFTPLANNER_TODAY='2026-10-20',
)
class WeekNavigationTests(StaticLiveServerTestCase):
    def setUp(self):
        call_command('seed_demo', verbosity=0)
        self.client.force_login(User.objects.get(email='nora.krueger@example.com'))
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()

    def tearDown(self):
        self.browser.close()
        self.playwright.stop()

    def page_for(self, javascript=True):
        context = self.browser.new_context(java_script_enabled=javascript)
        cookie = self.client.cookies['sessionid']
        context.add_cookies(
            [{'name': 'sessionid', 'value': cookie.value, 'url': self.live_server_url}]
        )
        page = context.new_page()
        page.goto(self.live_server_url + '/bedarf/?month=2026-11&week=45')
        return page

    def test_change_week_warns_about_unsaved_data(self):
        page = self.page_for()
        select = page.locator('#planning-week')
        field = page.locator('#demand-form input[type=number]').first
        field.fill('2')
        page.once('dialog', lambda dialog: dialog.dismiss())
        select.select_option('46')
        expect(select).to_have_value('45')
        expect(field).to_have_value('2')
        page.once('dialog', lambda dialog: dialog.accept())
        select.select_option('46')
        page.wait_for_url('**week=46')
        expect(page.locator('#planning-week')).to_have_value('46')

    def test_select_and_submit_without_javascript(self):
        page = self.page_for(javascript=False)
        page.locator('#planning-week').select_option('46')
        page.get_by_role('button', name='Anzeigen').click()
        page.wait_for_url('**week=46')
        expect(page.locator('#planning-week')).to_have_value('46')
