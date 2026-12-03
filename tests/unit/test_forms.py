"""Unit-Tests für die Validierungsmethoden der Formulare (forms.py).

Testfälle TC-U-81 bis TC-U-90 aus docs/testing/testfaelle.md (REQ-02, REQ-03, REQ-11,
REQ-14, REQ-22). Geprüft wird jeweils eine einzelne ``clean``-Methode: Die Eingabe wird
direkt als ``cleaned_data`` gesetzt, das Unternehmen ist ein ungespeichertes Objekt mit
fester ID. Der Datenbankzugriff in ``clean_email`` wird durch ein Testdouble ersetzt.
"""

from datetime import date, time
from types import SimpleNamespace
from unittest import mock

from django import forms
from django.test import SimpleTestCase

from apps.planning.forms import (
    CorrectionForm,
    EmployeeForm,
    OpeningForm,
    TemplateForm,
    VacationForm,
)
from apps.planning.models import Company, ShiftTemplate

COMPANY = Company(pk=1, name='Testbetrieb', slug='test')
STRONG_PASSWORD = 'Schichtplan-Sicher-2026'


def template_form(start, end):
    form = TemplateForm(instance=ShiftTemplate(company=COMPANY), company=COMPANY)
    form.cleaned_data = {'name': 'Frühschicht', 'start': start, 'end': end}
    return form


class TemplateFormTests(SimpleTestCase):
    def test_tc_u_81_template_end_must_be_after_start(self):
        """TC-U-81 (GW, REQ-03 AK 2): Ende gleich oder vor Beginn ist ungültig."""
        for end in [time(8, 0), time(7, 59)]:
            with self.subTest(end=end), self.assertRaises(forms.ValidationError):
                template_form(time(8, 0), end).clean()

    def test_tc_u_82_template_one_minute_is_valid(self):
        """TC-U-82 (GW, REQ-03): Ende eine Minute nach Beginn ist gültig."""
        data = template_form(time(8, 0), time(8, 1)).clean()
        self.assertEqual(data['end'], time(8, 1))


class VacationFormTests(SimpleTestCase):
    def vacation_form(self, start, end):
        form = VacationForm(company=COMPANY)
        form.cleaned_data = {'start': start, 'end': end}
        return form

    def test_tc_u_83_vacation_end_before_start_is_invalid(self):
        """TC-U-83 (GW, REQ-14): Urlaubsende einen Tag vor Beginn ist ungültig."""
        with self.assertRaisesMessage(forms.ValidationError, 'nicht vor dem Beginn'):
            self.vacation_form(date(2026, 12, 10), date(2026, 12, 9)).clean()

    def test_tc_u_84_single_vacation_day_is_valid(self):
        """TC-U-84 (GW, REQ-14): Ein einzelner Urlaubstag (Beginn = Ende) ist gültig."""
        data = self.vacation_form(date(2026, 12, 10), date(2026, 12, 10)).clean()
        self.assertEqual(data['start'], data['end'])


class EmployeeFormTests(SimpleTestCase):
    def test_tc_u_85_password_rules(self):
        """TC-U-85 (ÄK, REQ-02): Leeres Passwort bleibt leer, schwaches wird abgelehnt."""
        form = EmployeeForm(company=COMPANY)
        form.cleaned_data = {'password': ''}
        self.assertEqual(form.clean_password(), '')
        form.cleaned_data = {'password': STRONG_PASSWORD}
        self.assertEqual(form.clean_password(), STRONG_PASSWORD)
        form.cleaned_data = {'password': '12345'}
        with self.assertRaises(forms.ValidationError):
            form.clean_password()

    def test_tc_u_86_missing_fields_when_creating(self):
        """TC-U-86 (ÄK, REQ-02 AK 2): Beim Anlegen werden alle Pflichtfelder genannt."""
        form = EmployeeForm(data={}, company=COMPANY)
        self.assertFalse(form.is_valid())
        self.assertEqual(
            form.missing_fields(),
            [
                'Vorname',
                'Nachname',
                'E-Mail (Anmeldename)',
                'Vertragsart',
                'Wochenstunden',
                'Startpasswort',
            ],
        )

    def test_tc_u_87_password_optional_when_editing(self):
        """TC-U-87 (ÄK, ABW-02): Beim Bearbeiten ist das Passwort kein Pflichtfeld."""
        employee = SimpleNamespace(user_id=5)
        form = EmployeeForm(data={}, employee=employee, company=COMPANY, initial={})
        self.assertFalse(form.is_valid())
        self.assertNotIn('Startpasswort', form.missing_fields())

    @mock.patch('apps.planning.forms.User')
    def test_tc_u_88_email_lowercase_and_unique(self, user):
        """TC-U-88 (ÄK, REQ-02): E-Mail wird kleingeschrieben; vergebene Adresse abgelehnt."""
        form = EmployeeForm(company=COMPANY)
        form.cleaned_data = {'email': 'Mia.Hansen@Example.com'}
        user.objects.filter.return_value.exists.return_value = False
        self.assertEqual(form.clean_email(), 'mia.hansen@example.com')
        user.objects.filter.assert_called_with(username__iexact='mia.hansen@example.com')
        user.objects.filter.return_value.exists.return_value = True
        with self.assertRaisesMessage(forms.ValidationError, 'bereits vergeben'):
            form.clean_email()


class SmallFormTests(SimpleTestCase):
    def test_tc_u_89_correction_form_rejects_person_and_swap_together(self):
        """TC-U-89 (ET, REQ-11): Person zuweisen und gleichzeitig tauschen ist widersprüchlich."""
        plan = mock.MagicMock()
        plan.month.company = COMPANY
        form = CorrectionForm(plan=plan, assignment=SimpleNamespace(pk=1))
        form.cleaned_data = {'employee': 'Mia', 'swap': 'Position 2'}
        with self.assertRaisesMessage(forms.ValidationError, 'zwei Positionen tauschen'):
            form.clean()
        for data in [{'employee': 'Mia', 'swap': None}, {'employee': None, 'swap': 'P2'}]:
            form.cleaned_data = data
            self.assertEqual(form.clean(), data)

    def test_tc_u_90_opening_form_initial_values_from_month(self):
        """TC-U-90 (ÄK, REQ-22): Geöffnete Wochentage des Monats sind vorausgewählt."""
        form = OpeningForm(month=SimpleNamespace(open_weekdays='012345'))
        self.assertEqual(form.initial, {'weekdays': list('012345'), 'day_state': 'open'})
        self.assertEqual(OpeningForm().initial, {})
