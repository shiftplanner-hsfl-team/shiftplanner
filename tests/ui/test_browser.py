"""Echte Chromium-Tests gegen Django + SQLite-Testdatenbank (QR-07)."""

import os
from pathlib import Path

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.core.management import call_command
from django.test import override_settings
from playwright.sync_api import expect, sync_playwright

from apps.planning.models import Assignment, Employee, Month, Submission
from apps.planning.services import generate_plan


@override_settings(
    DEBUG=True,
    PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'],
    SHIFTPLANNER_TODAY='2026-10-20',
)
class BrowserTests(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.artifacts = Path(os.environ.get('UI_ARTIFACT_DIR', 'test-artifacts'))
        cls.artifacts.mkdir(parents=True, exist_ok=True)

    def setUp(self):
        call_command('seed_demo', verbosity=0)
        self.ben_id = Employee.objects.get(user__first_name='Ben').pk
        if self._testMethodName in (
            'test_planner_can_remove_position_after_preview',
            'test_auto_fill_button_preserves_existing_plan',
            'test_publish_plan_and_switch_employee_visibility',
            'test_unfilled_tile_reaches_list_on_mobile',
        ):
            Submission.objects.update(submitted=True)
            generate_plan(Month.objects.get())
        if self._testMethodName == 'test_unfilled_tile_reaches_list_on_mobile':
            missing = Assignment.objects.filter(employee__isnull=True)
            later = Assignment.objects.filter(date__gte='2026-11-09').first()
            self.assertIsNotNone(later)
            later.employee = None
            later.employee_name = ''
            later.priority = None
            later.save(update_fields=['employee', 'employee_name', 'priority'])
            self.later_date = later.date
            missing.exclude(pk=later.pk).delete()
        if self._testMethodName == 'test_prepared_future_months_allow_ten_availability_entries':
            call_command('prepare_usertests', verbosity=0)
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.browser_context = self.browser.new_context(viewport={'width': 1440, 'height': 1000})
        self.page = self.browser_context.new_page()
        self.js_errors = []
        self.page.on('pageerror', lambda e: self.js_errors.append(str(e)))

    def tearDown(self):
        self.page.screenshot(
            path=str(self.artifacts / f'{self._testMethodName}.png'), full_page=True
        )
        self.browser_context.close()
        self.browser.close()
        self.playwright.stop()
        self.assertEqual(self.js_errors, [])

    def login(self, name):
        self.page.goto(self.live_server_url + '/anmelden/')
        self.page.get_by_label('E-Mail-Adresse').fill(name + '@example.com')
        self.page.get_by_label('Passwort', exact=True).fill('ShiftDemo2026!')
        self.page.get_by_role('button', name='Anmelden', exact=True).click()
        self.page.wait_for_url(self.live_server_url + '/')

    def logout(self):
        # The desktop sidebar and mobile avatar both submit the same protected logout.
        self.page.locator('form[action="/abmelden/"]:visible button').first.click()
        self.page.wait_for_url('**/anmelden/')

    def assert_no_overflow(self):
        self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= innerWidth'))

    def test_empty_company_login_and_setup_are_isolated(self):
        self.login('planer1')
        expect(self.page.locator('.branch')).to_contain_text('TESTUNTERNEHMEN 1')
        self.page.get_by_role('link', name='Mitarbeitende', exact=True).click()
        expect(self.page.locator('main')).not_to_contain_text('Lea Meyer')
        self.page.get_by_role('link', name='Schichtvorlagen', exact=True).click()
        self.page.get_by_label('Name der Vorlage', exact=True).fill('Nur für Testunternehmen 1')
        self.page.get_by_label('Beginn', exact=True).fill('09:00')
        self.page.get_by_label('Ende', exact=True).fill('15:00')
        self.page.get_by_role('button', name='Vorlage speichern').click()
        expect(self.page.get_by_role('heading', name='Nur für Testunternehmen 1')).to_be_visible()
        self.logout()
        self.login('nora.krueger')
        self.page.get_by_role('link', name='Schichtvorlagen', exact=True).click()
        expect(self.page.get_by_role('heading', name='Frühschicht', exact=True)).to_be_visible()
        expect(self.page.locator('main')).not_to_contain_text('Nur für Testunternehmen 1')
        self.logout()
        self.login('planer2')
        self.page.set_viewport_size({'width': 360, 'height': 900})
        expect(self.page.locator('main')).to_contain_text('Testunternehmen 2')
        self.assert_no_overflow()
        self.page.goto(self.live_server_url + '/vorlagen/')
        expect(self.page.locator('main')).not_to_contain_text('Nur für Testunternehmen 1')

    @override_settings(SHIFTPLANNER_TODAY='2026-11-20')
    def test_prepared_future_months_allow_ten_availability_entries(self):

        self.page.set_viewport_size({'width': 360, 'height': 900})
        for login, month, week in [('mia.hansen', '2026-12', 50), ('tom.weber', '2027-01', 1)]:
            self.login(login)
            self.page.goto(
                self.live_server_url + f'/meine-verfuegbarkeiten/?month={month}&week={week}'
            )
            fields = self.page.locator('select[data-mirror]')
            self.assertGreaterEqual(fields.count(), 10)
            for i in range(10):
                expect(fields.nth(i)).to_be_enabled()
                fields.nth(i).select_option('2')
            self.page.get_by_role('button', name='Entwurf speichern', exact=True).click()
            expect(self.page.get_by_role('status')).to_contain_text('Entwurf gespeichert')
            self.page.get_by_role('button', name='Angaben abgeben', exact=True).click()
            expect(self.page.get_by_role('status')).to_contain_text('Alles abgegeben')
            self.assert_no_overflow()
            self.logout()

    def test_week_controls_match_height_and_navigate(self):
        self.login('nora.krueger')
        self.page.get_by_role('link', name='Personalbedarf', exact=True).click()
        week = self.page.get_by_label('Woche', exact=True)
        for width in (1440, 360):
            self.page.set_viewport_size({'width': width, 'height': 900})
            expect(week).to_have_value('43')
            for control in ('Anzeigen', 'Vorherige Woche', 'Aktuelle Woche', 'Nächste Woche'):
                role = 'button' if control == 'Anzeigen' else 'link'
                button = self.page.get_by_role(role, name=control, exact=True)
                self.assertEqual(week.bounding_box()['height'], button.bounding_box()['height'])
            self.page.get_by_role('link', name='Nächste Woche').click()
            expect(week).to_have_value('44')
            self.page.get_by_role('link', name='Vorherige Woche').click()
            self.page.goto(self.live_server_url + '/bedarf/?month=2026-11&week=46')
            self.page.get_by_role('link', name='Aktuelle Woche', exact=True).click()
            expect(self.page.get_by_label('Planungsmonat')).to_have_value('2026-10')
            expect(week).to_have_value('43')
            self.assert_no_overflow()

    def test_planner_demand_template_and_qualification(self):
        self.login('nora.krueger')
        self.page.get_by_role('link', name='Personalbedarf', exact=True).click()
        total = self.page.locator('input[name^="total_"]').first
        field_id = total.get_attribute('id')
        total.fill('4')
        self.page.get_by_role('button', name='Bedarf speichern', exact=True).click()
        expect(self.page.locator('#' + field_id)).to_have_value('4')
        self.page.reload()
        expect(self.page.locator('#' + field_id)).to_have_value('4')
        self.page.get_by_role('link', name='Schichtvorlagen', exact=True).click()
        self.page.get_by_label('Name der Vorlage', exact=True).fill('Wochenendschicht')
        self.page.get_by_label('Beginn', exact=True).fill('09:00')
        self.page.get_by_label('Ende', exact=True).fill('15:00')
        self.page.get_by_role('button', name='Vorlage speichern').click()
        expect(
            self.page.get_by_role('heading', name='Wochenendschicht', exact=True)
        ).to_be_visible()
        self.page.get_by_role('link', name='Qualifikationen', exact=True).click()
        self.page.get_by_label('Bezeichnung', exact=True).fill('Lager')
        self.page.get_by_label('Lea Meyer', exact=True).check()
        self.page.get_by_role('button', name='Änderungen speichern').click()
        expect(self.page.get_by_role('link', name='Lager', exact=True)).to_be_visible()
        self.assertEqual(
            self.page.locator('img').evaluate_all(
                '(xs)=>xs.filter(i=>!i.complete||!i.naturalWidth).length'
            ),
            0,
        )

    def test_mobile_save_submit_then_generate_month(self):
        self.page.set_viewport_size({'width': 360, 'height': 900})
        for name in ['ben.fischer', 'eva.koch']:
            self.login(name)
            self.page.goto(self.live_server_url + '/meine-verfuegbarkeiten/?month=2026-11')
            field = self.page.locator('select[data-mirror]').first
            field.select_option('1')
            self.page.get_by_role('button', name='Entwurf speichern', exact=True).click()
            expect(self.page.get_by_role('status')).to_contain_text('Entwurf gespeichert')
            expect(self.page.locator('select[data-mirror]').first).to_have_value('1')
            self.page.get_by_role('button', name='Angaben abgeben', exact=True).click()
            expect(self.page.get_by_role('status')).to_contain_text('Alles abgegeben')
            self.assert_no_overflow()
            self.logout()
        self.page.set_viewport_size({'width': 1440, 'height': 1000})
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/erzeugen/?month=2026-11')
        self.page.get_by_role('button', name='Schichtplan erzeugen', exact=True).click()
        self.page.wait_for_url('**/plan/?*')
        expect(self.page.get_by_text('Erzeugt · Bearbeitbar', exact=True)).to_be_visible()
        self.page.screenshot(path=str(self.artifacts / 'plan-desktop.png'), full_page=True)
        self.page.get_by_role('link', name='Unbesetzte Schichten ansehen', exact=True).click()
        expect(self.page.get_by_role('heading', name='Unbesetzte Schichten')).to_be_visible()
        expect(self.page.get_by_role('table')).to_contain_text('06.11.')

    def test_unfilled_tile_reaches_list_on_mobile(self):
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/?month=2026-11&week=45')
        tile = self.page.get_by_role('link', name='Unbesetzte Positionen anzeigen: 1')
        expect(tile).to_be_in_viewport()
        self.page.set_viewport_size({'width': 360, 'height': 900})
        expect(tile).to_be_visible()
        expect(self.page.get_by_text('Die Liste zeigt alle Wochen.')).to_be_visible()
        self.assert_no_overflow()
        tile.click()
        self.page.wait_for_url('**/plan/unbesetzt/?month=2026-11')
        expect(self.page.get_by_role('heading', name='Unbesetzte Schichten')).to_be_visible()
        expect(self.page.get_by_role('table')).to_contain_text(self.later_date.strftime('%d.%m.'))

    def test_planner_can_remove_position_after_preview(self):
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/?month=2026-11&week=45')
        self.page.get_by_text('Besetzung bearbeiten', exact=True).first.click()
        self.page.get_by_role('link', name='bearbeiten').first.click()
        expect(self.page.get_by_role('heading', name='Position bearbeiten')).to_be_visible()
        self.page.get_by_role('button', name='Änderung prüfen').click()
        expect(self.page.get_by_text('Neue Besetzung:')).to_be_visible()
        self.page.get_by_role('button', name='Änderung bestätigen').click()
        expect(self.page.get_by_role('status')).to_contain_text('Plankorrektur wurde gespeichert')

    def test_open_submissions_require_confirmation_before_generating(self):
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/erzeugen/?month=2026-11')
        expect(self.page.get_by_text('2 Abgaben noch offen', exact=True)).to_be_visible()
        checkbox = self.page.get_by_role('checkbox', name='Ich habe die offenen Abgaben geprüft')
        expect(checkbox).to_be_visible()
        checkbox.check()
        self.page.get_by_role('button', name='Schichtplan erzeugen', exact=True).click()
        self.page.wait_for_url('**/plan/?*')
        expect(self.page.get_by_text('Erzeugt · Bearbeitbar', exact=True)).to_be_visible()

    def test_auto_fill_button_preserves_existing_plan(self):
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/unbesetzt/?month=2026-11')
        self.page.get_by_role('button', name='Unbesetzte Positionen automatisch füllen').click()
        expect(self.page.get_by_role('status')).to_contain_text('Keine weitere passende Person')
        expect(self.page.get_by_role('heading', name='Unbesetzte Schichten')).to_be_visible()

    def test_publish_plan_and_switch_employee_visibility(self):
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/plan/?month=2026-11')
        self.page.get_by_role('link', name='Plan veröffentlichen', exact=True).click()
        expect(self.page.get_by_role('heading', name='Veröffentlichung prüfen')).to_be_visible()
        self.page.get_by_role('checkbox', name='Ich habe die Hinweise geprüft').check()
        self.page.get_by_role('button', name='Plan veröffentlichen', exact=True).click()
        expect(self.page.get_by_role('status')).to_contain_text('für Mitarbeitende veröffentlicht')
        self.logout()
        self.page.set_viewport_size({'width': 360, 'height': 900})
        self.login('lea.meyer')
        self.page.goto(self.live_server_url + '/?month=2026-11')
        self.page.get_by_role('link', name='Schichtplan ansehen', exact=True).click()
        expect(
            self.page.get_by_role('heading', name='Meine Schichten', exact=True)
        ).to_be_visible()
        expect(self.page.locator('.published-shift').first).to_be_visible()
        expect(self.page.get_by_text('Ben Fischer', exact=True)).to_have_count(0)
        expect(self.page.get_by_role('table')).to_be_visible()
        self.page.get_by_role('link', name='Nächste Woche', exact=True).click()
        expect(self.page.get_by_role('heading', name='KW 46', exact=True)).to_be_visible()
        self.page.get_by_role('link', name='Vorherige Woche', exact=True).click()
        expect(self.page.get_by_role('heading', name='KW 45', exact=True)).to_be_visible()
        self.assert_no_overflow()
        self.page.screenshot(path=str(self.artifacts / 'published-own-mobile.png'), full_page=True)
        self.logout()
        self.page.set_viewport_size({'width': 1440, 'height': 1000})
        self.login('nora.krueger')
        self.page.goto(self.live_server_url + '/mitarbeitende/?month=2026-11')
        self.page.get_by_label('Plansicht für Mitarbeitende', exact=True).select_option('team')
        self.page.get_by_role('button', name='Plansicht speichern').click()
        expect(self.page.get_by_role('status')).to_contain_text('gilt ab sofort')
        self.logout()
        self.page.set_viewport_size({'width': 360, 'height': 900})
        self.login('lea.meyer')
        self.page.goto(self.live_server_url + '/mein-schichtplan/?month=2026-11')
        expect(
            self.page.get_by_role('heading', name='Schichtplan des Teams', exact=True)
        ).to_be_visible()
        expect(self.page.get_by_text('Unbesetzt', exact=True).first).to_be_visible()
        self.assert_no_overflow()
        self.page.screenshot(
            path=str(self.artifacts / 'published-team-mobile.png'), full_page=True
        )

    def test_mobile_360_and_keyboard_login(self):
        self.page.set_viewport_size({'width': 360, 'height': 900})
        self.page.goto(self.live_server_url + '/anmelden/')
        self.page.get_by_label('E-Mail-Adresse').fill('lea.meyer@example.com')
        self.page.keyboard.press('Tab')
        self.page.keyboard.type('ShiftDemo2026!')
        self.page.keyboard.press('Enter')
        self.page.wait_for_url(self.live_server_url + '/')
        self.page.goto(self.live_server_url + '/meine-verfuegbarkeiten/?month=2026-11')
        self.assert_no_overflow()
        expect(self.page.locator('.day-card:visible')).to_have_count(4)
        self.page.get_by_role('button', name='Weitere Tage').click()
        expect(self.page.locator('.day-card:visible')).to_have_count(6)
        self.assert_no_overflow()
        self.page.screenshot(path=str(self.artifacts / 'availability-mobile.png'), full_page=True)

    def test_employee_privacy_returns_403(self):
        self.login('lea.meyer')
        for path in ['/bedarf/', f'/verfuegbarkeiten/{self.ben_id}/']:
            response = self.page.goto(self.live_server_url + path)
            self.assertEqual(response.status, 403)
            expect(self.page.get_by_role('heading', name='Kein Zugriff')).to_be_visible()
            expect(self.page.get_by_text('Ben Fischer', exact=True)).to_have_count(0)
