"""Unit-Tests für Wochen-Stundenplan, Öffnungstage, Prüfsumme und kleine Prüfmethoden.

Testfälle TC-U-107 bis TC-U-125 aus docs/testing/testfaelle.md (REQ-02, REQ-03, REQ-10,
REQ-11, REQ-15, REQ-22, QR-03). ``published_timetable`` ist die Logik hinter der Ansicht
„Mein Schichtplan“ (Aufgabe M2 im Nutzertest). Monate, Positionen und Ausnahmetage werden
als einfache Objekte übergeben; Datenbankzugriffe in ``correction_state``, ``clean_name`` und
``is_planner`` ersetzen Testdoubles.
"""

from datetime import date, time
from types import SimpleNamespace
from unittest import mock

from django import forms
from django.test import SimpleTestCase, override_settings

from apps.planning import services, views
from apps.planning.corrections import correction_state
from apps.planning.forms import TemplateForm
from apps.planning.models import Company, ShiftTemplate
from apps.planning.publications import published_timetable

NOVEMBER = SimpleNamespace(date=date(2026, 11, 1))
COMPANY = Company(pk=1, name='Testbetrieb', slug='test')


def published(day, start, end, name, employee_id=None):
    return SimpleNamespace(
        date=date(2026, 11, day),
        start=time(start),
        end=time(end),
        shift_name=name,
        employee_id=employee_id,
    )


class FakeExceptions:
    """Ersetzt ``month.day_exceptions`` (abweichende Öffnungstage, REQ-22)."""

    def __init__(self, entries):
        self.entries = [SimpleNamespace(date=day, is_open=is_open) for day, is_open in entries]

    def all(self):
        return self.entries

    def values_list(self, *fields):
        return [(e.date, e.is_open) for e in self.entries]


def month(weekdays='012345', exceptions=()):
    return SimpleNamespace(
        date=date(2026, 12, 1), open_weekdays=weekdays, day_exceptions=FakeExceptions(exceptions)
    )


@override_settings(SHIFTPLANNER_TODAY='2026-12-03')
class PublishedTimetableTests(SimpleTestCase):
    def test_tc_u_107_requested_week_with_navigation(self):
        """TC-U-107 (ÄK, REQ-10): Woche ab 9.11. – KW 46, Vor- und Folgewoche gesetzt."""
        result = published_timetable(NOVEMBER, [], requested_week='2026-11-09')
        self.assertEqual(
            (result['week_start'], result['week_end']), (date(2026, 11, 9), date(2026, 11, 15))
        )
        self.assertEqual(result['week_number'], 46)
        self.assertEqual(
            (result['previous_week'], result['next_week']), ('2026-11-02', '2026-11-16')
        )

    def test_tc_u_108_invalid_week_falls_back_to_first_shift(self):
        """TC-U-108 (ÄK): Kein Montag bzw. Text – Woche der ersten veröffentlichten Schicht."""
        rows = [published(4, 8, 14, 'Frühschicht', 1)]
        for requested in ['2026-11-10', 'abc', None]:
            with self.subTest(requested=requested):
                result = published_timetable(NOVEMBER, rows, requested_week=requested)
                self.assertEqual(result['selected_monday'], '2026-11-02')

    @override_settings(SHIFTPLANNER_TODAY='2026-11-18')
    def test_tc_u_109_current_month_opens_current_week(self):
        """TC-U-109 (ÄK): Im laufenden Monat öffnet die Woche mit dem heutigen Tag."""
        result = published_timetable(NOVEMBER, [published(4, 8, 14, 'Frühschicht')])
        self.assertEqual(result['week_start'], date(2026, 11, 16))

    def test_tc_u_110_first_week_without_shifts(self):
        """TC-U-110 (GW): Ohne Schichten erste Woche (ab 26.10.), kein Vorgänger."""
        result = published_timetable(NOVEMBER, [])
        self.assertFalse(result['has_month_shifts'])
        self.assertEqual(result['week_start'], date(2026, 10, 26))
        self.assertIsNone(result['previous_week'])
        self.assertTrue(result['timetable_days'][0]['outside'])

    def test_tc_u_111_last_week_marks_days_of_next_month(self):
        """TC-U-111 (GW): Letzte Woche ab 30.11. – kein Nachfolger, Dezembertage „outside“."""
        result = published_timetable(NOVEMBER, [], requested_week='2026-11-30')
        self.assertIsNone(result['next_week'])
        outside = [day['outside'] for day in result['timetable_days']]
        self.assertEqual(outside, [False, True, True, True, True, True, True])

    def test_tc_u_112_rows_grouped_by_shift_and_sorted_by_time(self):
        """TC-U-112 (ÄK, REQ-10): Zeilen je Schicht, nach Beginn sortiert; andere Wochen fehlen."""
        rows = [
            published(9, 14, 20, 'Spätschicht', 2),
            published(10, 8, 14, 'Frühschicht', 1),
            published(16, 8, 14, 'Frühschicht', 1),
        ]
        result = published_timetable(NOVEMBER, rows, requested_week='2026-11-09')
        self.assertEqual(
            [r['name'] for r in result['timetable_rows']], ['Frühschicht', 'Spätschicht']
        )
        early_cells = result['timetable_rows'][0]['cells']
        self.assertEqual([len(c['positions']) for c in early_cells], [0, 1, 0, 0, 0, 0, 0])

    def test_tc_u_113_own_positions_are_marked(self):
        """TC-U-113 (ÄK, REQ-10): Eigene Positionen der angemeldeten Person sind markiert."""
        rows = [published(9, 8, 14, 'Frühschicht', 1), published(9, 8, 14, 'Frühschicht', 2)]
        result = published_timetable(NOVEMBER, rows, requested_week='2026-11-09', employee_id=1)
        monday = result['timetable_rows'][0]['cells'][0]['positions']
        self.assertEqual([p['own'] for p in monday], [True, False])

    def test_tc_u_114_week_options_cover_whole_month(self):
        """TC-U-114 (GW): Sechs Wochen für November 2026, von KW 44 bis KW 49."""
        options = published_timetable(NOVEMBER, [])['week_options']
        self.assertEqual([o['number'] for o in options], [44, 45, 46, 47, 48, 49])
        self.assertEqual(options[0]['value'], '2026-10-26')
        self.assertEqual(options[-1]['end'], date(2026, 12, 6))


class OpeningDayTests(SimpleTestCase):
    def test_tc_u_115_open_days_default_monday_to_saturday(self):
        """TC-U-115 (ÄK, REQ-22): Standard Mo–Sa – Dezember 2026 hat 27 Öffnungstage."""
        days = services.open_days(month())
        self.assertEqual(len(days), 27)
        self.assertNotIn(date(2026, 12, 6), days)

    def test_tc_u_116_open_days_with_exceptions(self):
        """TC-U-116 (ET, REQ-22): Verkaufsoffener Sonntag 6.12. offen, 24.12. geschlossen."""
        days = services.open_days(
            month(exceptions=[(date(2026, 12, 6), True), (date(2026, 12, 24), False)])
        )
        self.assertIn(date(2026, 12, 6), days)
        self.assertNotIn(date(2026, 12, 24), days)
        self.assertEqual(days, sorted(days))

    def test_tc_u_117_open_days_including_sunday(self):
        """TC-U-117 (GW, REQ-22): Alle sieben Wochentage – jeder Kalendertag ist geöffnet."""
        self.assertEqual(len(services.open_days(month(weekdays='0123456'))), 31)

    def test_tc_u_118_opening_summary_text(self):
        """TC-U-118 (ÄK, REQ-22): Zusammenfassung nennt Wochentage und Ausnahmen."""
        text = views.opening_summary(
            month(exceptions=[(date(2026, 12, 6), True), (date(2026, 12, 24), False)])
        )
        self.assertEqual(
            text,
            'Mo, Di, Mi, Do, Fr, Sa geöffnet · zusätzlich geöffnet: 06.12. · geschlossen: 24.12.',
        )

    def test_tc_u_119_opening_summary_without_exceptions(self):
        """TC-U-119 (GW, REQ-22): Ohne Ausnahmen nur die Wochentage."""
        self.assertEqual(
            views.opening_summary(month(weekdays='01234')), 'Mo, Di, Mi, Do, Fr geöffnet'
        )


class CorrectionStateTests(SimpleTestCase):
    @staticmethod
    def plan(rows):
        plan = mock.MagicMock()
        plan.assignments.order_by.return_value.values_list.return_value = rows
        return plan

    def test_tc_u_120_state_is_stable_for_same_assignments(self):
        """TC-U-120 (ÄK, REQ-11): Gleicher Planstand ergibt dieselbe SHA-256-Prüfsumme."""
        first = correction_state(self.plan([(1, 5), (2, None)]))
        self.assertEqual(first, correction_state(self.plan([(1, 5), (2, None)])))
        self.assertEqual(len(first), 64)

    def test_tc_u_121_state_changes_when_person_changes(self):
        """TC-U-121 (ET, REQ-11): Geänderte Zuweisung ergibt eine andere Prüfsumme."""
        self.assertNotEqual(
            correction_state(self.plan([(1, 5), (2, None)])),
            correction_state(self.plan([(1, 5), (2, 6)])),
        )


class UniqueNameTests(SimpleTestCase):
    def form(self, pk=None):
        form = TemplateForm(instance=ShiftTemplate(company=COMPANY, pk=pk), company=COMPANY)
        form.cleaned_data = {'name': 'Frühschicht'}
        return form

    @mock.patch.object(ShiftTemplate, 'objects')
    def test_tc_u_122_unique_name_within_company(self, objects):
        """TC-U-122 (ÄK, REQ-03): Freier Name wird übernommen, vergebener abgelehnt."""
        objects.filter.return_value.exists.return_value = False
        self.assertEqual(self.form().clean_name(), 'Frühschicht')
        objects.filter.assert_called_with(company=COMPANY, name='Frühschicht')
        objects.filter.return_value.exists.return_value = True
        with self.assertRaisesMessage(forms.ValidationError, 'bereits vergeben'):
            self.form().clean_name()

    @mock.patch.object(ShiftTemplate, 'objects')
    def test_tc_u_123_editing_excludes_own_record(self, objects):
        """TC-U-123 (ÄK, REQ-03): Beim Bearbeiten zählt der eigene Datensatz nicht als Dublette."""
        objects.filter.return_value.exclude.return_value.exists.return_value = False
        self.assertEqual(self.form(pk=4).clean_name(), 'Frühschicht')
        objects.filter.return_value.exclude.assert_called_once_with(pk=4)


class PlannerRoleTests(SimpleTestCase):
    def test_tc_u_124_planner_group_grants_planner_role(self):
        """TC-U-124 (ÄK, QR-03): Nur Konten der Gruppe „Planung“ gelten als Planung."""
        user = mock.MagicMock()
        user.groups.filter.return_value.exists.return_value = True
        self.assertTrue(views.is_planner(user))
        user.groups.filter.assert_called_with(name='Planung')
        user.groups.filter.return_value.exists.return_value = False
        self.assertFalse(views.is_planner(user))

    @override_settings(SHIFTPLANNER_TODAY=None)
    def test_tc_u_125_today_without_demo_date_uses_local_date(self):
        """TC-U-125 (ÄK): Ohne Demodatum gilt das lokale Datum der Zeitzone."""
        with mock.patch(
            'apps.planning.services.timezone.localdate', return_value=date(2027, 2, 1)
        ):
            self.assertEqual(services.today(), date(2027, 2, 1))
