"""Unit-Tests für einzelne Methoden des Regelmoduls (rules.py) und des Feiertagsfilters.

Testfälle TC-U-21 bis TC-U-37 aus docs/testing/testfaelle.md (RB-01, RB-03).
Ergänzt nach dem Feedback zu P5: Jede öffentliche Methode von rules.py hat mindestens
einen eigenen Unit-Test. Ohne Datenbank und ohne HTTP (SimpleTestCase).
"""

from datetime import date, datetime, time

from django.test import SimpleTestCase

from apps.planning import rules
from apps.planning.rules import Shift
from apps.planning.templatetags.planning_extras import holiday


def shift(day, start, end):
    """Schicht im November 2026 (2.11. = Montag, KW 45)."""
    return Shift(date(2026, 11, day), time(*start), time(*end))


class ShiftPropertyTests(SimpleTestCase):
    def test_tc_u_21_begins_and_ends_combine_day_and_time(self):
        """TC-U-21 (ÄK): Beginn und Ende werden mit dem Datum zu datetime verbunden."""
        candidate = shift(2, (8, 0), (14, 30))
        self.assertEqual(candidate.begins, datetime(2026, 11, 2, 8, 0))
        self.assertEqual(candidate.ends, datetime(2026, 11, 2, 14, 30))

    def test_tc_u_22_minutes_include_partial_hours(self):
        """TC-U-22 (ÄK): Dauer in Minuten, auch bei angebrochenen Stunden."""
        self.assertEqual(shift(2, (8, 0), (14, 30)).minutes, 390)
        self.assertEqual(shift(2, (10, 15), (10, 45)).minutes, 30)


class WorkingHoursTests(SimpleTestCase):
    def test_tc_u_23_working_hours_without_break_up_to_6_hours(self):
        """TC-U-23 (GW): Bis einschließlich 6 h zählt die volle Dauer."""
        self.assertEqual(rules.working_hours(shift(2, (8, 0), (14, 0))), 6.0)
        self.assertEqual(rules.working_hours(shift(2, (8, 0), (12, 0))), 4.0)

    def test_tc_u_24_working_hours_subtract_30_minutes_break(self):
        """TC-U-24 (ÄK): 8-h-Schicht ergibt 7,5 h Arbeitszeit (§ 4 ArbZG)."""
        self.assertEqual(rules.working_hours(shift(2, (8, 0), (16, 0))), 7.5)

    def test_tc_u_25_working_hours_subtract_45_minutes_break(self):
        """TC-U-25 (ÄK): 10-h-Schicht ergibt 9,25 h Arbeitszeit (§ 4 ArbZG)."""
        self.assertEqual(rules.working_hours(shift(2, (8, 0), (18, 0))), 9.25)

    def test_tc_u_26_fmt_hours_uses_german_decimal_comma(self):
        """TC-U-26 (ÄK): Ganze Zahlen ohne Nachkommastellen, sonst Komma statt Punkt."""
        for value, expected in [(8.0, '8'), (11.5, '11,5'), (9.25, '9,25'), (0, '0')]:
            with self.subTest(value=value):
                self.assertEqual(rules.fmt_hours(value), expected)


class ViolationTests(SimpleTestCase):
    def test_tc_u_27_no_violation_returns_empty_list(self):
        """TC-U-27 (ÄK): Zulässige Schicht ergibt leere Liste und is_allowed True."""
        candidate = shift(3, (8, 0), (16, 0))
        self.assertEqual(rules.violations([shift(2, (8, 0), (16, 0))], candidate), [])
        self.assertTrue(rules.is_allowed([shift(2, (8, 0), (16, 0))], candidate))

    def test_tc_u_28_daily_violation_message_contains_hours_and_paragraph(self):
        """TC-U-28 (ET): Tagesgrenze überschritten – Meldung nennt Stunden und § 3."""
        messages = rules.violations([shift(2, (8, 0), (18, 0))], shift(2, (19, 0), (21, 0)))
        self.assertEqual(
            messages, ['Mehr als 10 Stunden Arbeitszeit am 02.11. (11,25 h, § 3 ArbZG).']
        )

    def test_tc_u_29_several_violations_are_reported_in_fixed_order(self):
        """TC-U-29 (ET): Tagesgrenze und Ruhezeit verletzt – zwei Meldungen, § 3 vor § 5."""
        existing = [shift(2, (8, 0), (18, 0)), shift(3, (6, 0), (12, 0))]
        messages = rules.violations(existing, shift(2, (18, 30), (21, 0)))
        self.assertEqual(len(messages), 2)
        self.assertIn('§ 3 ArbZG', messages[0])
        self.assertIn('nur 9 h statt 11 h (§ 5 ArbZG)', messages[1])

    def test_tc_u_30_rest_violation_after_previous_day(self):
        """TC-U-30 (ET): Spätschicht bis 22 Uhr, Folgetag ab 8 Uhr – nur 10 h Ruhezeit."""
        messages = rules.violations([shift(2, (14, 0), (22, 0))], shift(3, (8, 0), (12, 0)))
        self.assertEqual(
            messages, ['Ruhezeit zwischen 02.11. und 03.11. nur 10 h statt 11 h (§ 5 ArbZG).']
        )

    def test_tc_u_31_weekly_violation_names_calendar_week(self):
        """TC-U-31 (ET): 5 × 10-h-Schichten plus Samstag 4 h ergeben 50,25 h in KW 45."""
        week = [shift(day, (8, 0), (18, 0)) for day in range(2, 7)]
        messages = rules.violations(week, shift(7, (8, 0), (12, 0)))
        self.assertEqual(messages, ['Mehr als 48 Stunden in KW 45 (50,25 h, § 3 ArbZG).'])

    def test_tc_u_32_single_too_long_shift_is_not_allowed(self):
        """TC-U-32 (GW): Eine 11-h-Schicht allein überschreitet 10 h Arbeitszeit."""
        self.assertFalse(rules.is_allowed([], shift(2, (8, 0), (19, 0))))


class HolidayTests(SimpleTestCase):
    def test_tc_u_33_ten_statutory_holidays_in_schleswig_holstein(self):
        """TC-U-33 (ÄK): Genau zehn Feiertage, inklusive Reformationstag (SH seit 2018)."""
        days = rules.holidays(2026)
        self.assertEqual(len(days), 10)
        self.assertEqual(days[date(2026, 10, 31)], 'Reformationstag')
        self.assertEqual(days[date(2026, 10, 3)], 'Tag der Deutschen Einheit')

    def test_tc_u_34_moveable_holidays_2026(self):
        """TC-U-34 (ÄK): Ostern 2026 am 5.4. – davon abhängige Feiertage."""
        days = rules.holidays(2026)
        expected = {
            date(2026, 4, 3): 'Karfreitag',
            date(2026, 4, 6): 'Ostermontag',
            date(2026, 5, 14): 'Christi Himmelfahrt',
            date(2026, 5, 25): 'Pfingstmontag',
        }
        for day, name in expected.items():
            with self.subTest(day=day):
                self.assertEqual(days[day], name)

    def test_tc_u_35_holidays_of_other_states_are_not_included(self):
        """TC-U-35 (ÄK): Heilige Drei Könige, Fronleichnam, Buß- und Bettag gelten nicht in SH."""
        for day in [date(2026, 1, 6), date(2026, 6, 4), date(2026, 11, 18), date(2026, 12, 24)]:
            with self.subTest(day=day):
                self.assertEqual(rules.holiday_name(day), '')

    def test_tc_u_36_easter_sunday_earliest_and_latest_possible_date(self):
        """TC-U-36 (GW): Frühester (22.3.2285) und spätester (25.4.2038) Ostertermin."""
        self.assertEqual(rules.easter_sunday(2285), date(2285, 3, 22))
        self.assertEqual(rules.easter_sunday(2038), date(2038, 4, 25))
        self.assertEqual(rules.easter_sunday(2026), date(2026, 4, 5))

    def test_tc_u_37_template_filter_holiday(self):
        """TC-U-37 (ÄK): Template-Filter liefert Namen, leeren Text oder '' bei fehlendem Datum."""
        self.assertEqual(holiday(date(2026, 12, 25)), '1. Weihnachtstag')
        self.assertEqual(holiday(date(2026, 12, 24)), '')
        self.assertEqual(holiday(None), '')
