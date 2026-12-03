"""Unit-Tests für die Hilfsfunktionen der Präsentationsschicht (views.py).

Testfälle TC-U-65 bis TC-U-80 aus docs/testing/testfaelle.md (REQ-04, REQ-06, REQ-09,
REQ-10, RB-03). Geprüft werden reine Funktionen ohne Datenbank und ohne HTTP-Aufruf:
Formulardaten werden als Dictionary, Slots und Positionen als einfache Objekte übergeben.
"""

from datetime import date
from types import SimpleNamespace

from django.test import RequestFactory, SimpleTestCase
from django.urls import reverse

from apps.planning import views
from apps.planning.views import MAX_PER_SLOT


def slot(pk, day, template_id=1):
    return SimpleNamespace(pk=pk, date=day, template_id=template_id, template='Frühschicht')


def position(name, role):
    return SimpleNamespace(employee_id=1 if name else None, employee_name=name, role=role)


CASH = SimpleNamespace(pk=7, name='Kasse')
SALES = SimpleNamespace(pk=8, name='Verkauf')


class ParseMonthTests(SimpleTestCase):
    def test_tc_u_65_parse_month_valid_values_and_boundaries(self):
        """TC-U-65 (GW): JJJJ-MM wird zum Monatsersten; 2020-01 und 2100-12 sind gültig."""
        cases = {
            '2026-11': date(2026, 11, 1),
            '2020-01': date(2020, 1, 1),
            '2100-12': date(2100, 12, 1),
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(views.parse_month(raw), expected)

    def test_tc_u_66_parse_month_rejects_invalid_values(self):
        """TC-U-66 (GW/ÄK): Jahre außerhalb 2020–2100, Monat 13 und Text sind ungültig."""
        for raw in ['2019-12', '2101-01', '2026-13', '2026-1', 'abc', '']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                views.parse_month(raw)


class SelectedWeekTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_tc_u_67_selected_week_valid_and_fallback(self):
        """TC-U-67 (ÄK): Gültige Woche wird übernommen, sonst die vorausgewählte Woche."""
        weeks = [49, 50, 51, 52, 53]
        cases = {'': 50, '?week=52': 52, '?week=45': 50, '?week=abc': 50}
        for query, expected in cases.items():
            with self.subTest(query=query):
                request = self.factory.get('/plan/' + query)
                self.assertEqual(views.selected_week(request, weeks, 50), expected)

    def test_tc_u_68_selected_week_across_year_change(self):
        """TC-U-68 (GW): Januar 2027 beginnt in KW 53 – auch diese Woche ist wählbar."""
        weeks = [53, 1, 2, 3, 4]
        request = self.factory.get('/plan/?week=53')
        self.assertEqual(views.selected_week(request, weeks, 1), 53)


class DateHelperTests(SimpleTestCase):
    def test_tc_u_69_next_month_start_across_month_and_year(self):
        """TC-U-69 (GW): Folgemonat auch am Monatsende, Jahreswechsel und im Schaltjahr."""
        cases = [
            (date(2026, 11, 15), date(2026, 12, 1)),
            (date(2026, 12, 31), date(2027, 1, 1)),
            (date(2028, 1, 31), date(2028, 2, 1)),
            (date(2028, 2, 29), date(2028, 3, 1)),
        ]
        for day, expected in cases:
            with self.subTest(day=day):
                self.assertEqual(views.next_month_start(day), expected)

    def test_tc_u_70_go_keeps_month_and_week(self):
        """TC-U-70 (ÄK): Weiterleitung behält Monat und Woche als Parameter."""
        response = views.go('plan', {'month_value': '2026-11', 'week': 46})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f'{reverse("plan")}?month=2026-11&week=46')


class ParsePrioritiesTests(SimpleTestCase):
    def test_tc_u_71_parse_priorities_reads_values_and_skips_missing_slots(self):
        """TC-U-71 (ÄK, REQ-06): Werte 0–3 werden gelesen, Slots ohne Feld übersprungen."""
        slots = [
            slot(1, date(2026, 12, 7)),
            slot(2, date(2026, 12, 8)),
            slot(3, date(2026, 12, 9)),
        ]
        post = {'priority_1': '1', 'priority_3': '0'}
        self.assertEqual(views.parse_priorities(post, slots), [(slots[0], 1), (slots[2], 0)])

    def test_tc_u_72_parse_priorities_rejects_out_of_range_and_text(self):
        """TC-U-72 (GW, REQ-06): 4, −1 und Text sind keine gültige Priorität."""
        slots = [slot(1, date(2026, 12, 7))]
        for value in ['4', '-1', 'x']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                views.parse_priorities({'priority_1': value}, slots)


class ParseDemandTests(SimpleTestCase):
    def setUp(self):
        self.slots = [slot(1, date(2026, 12, 7)), slot(2, date(2026, 12, 8))]

    def test_tc_u_73_parse_demand_valid_input(self):
        """TC-U-73 (ÄK, REQ-04): Gesamtzahl und Mix werden gelesen; fehlender Mix zählt 0."""
        post = {'total_1': '3', 'need_1_7': '1'}
        rows, errors = views.parse_demand(post, self.slots, [CASH, SALES])
        self.assertEqual(errors, [])
        self.assertEqual(rows, [(self.slots[0], 3, [(CASH, 1), (SALES, 0)])])

    def test_tc_u_74_parse_demand_mix_greater_than_total(self):
        """TC-U-74 (ET, REQ-04): Mix über der Gesamtzahl erzeugt eine Fehlermeldung."""
        post = {'total_1': '1', 'need_1_7': '1', 'need_1_8': '1'}
        _, errors = views.parse_demand(post, self.slots, [CASH, SALES])
        self.assertEqual(
            errors, ['07.12. · Frühschicht: Der Besetzungsmix übersteigt die Gesamtzahl.']
        )

    def test_tc_u_75_parse_demand_boundaries_0_and_max(self):
        """TC-U-75 (GW, REQ-04): 0 und MAX_PER_SLOT sind gültig, −1 und MAX+1 nicht."""
        valid = {'total_1': '0', 'total_2': str(MAX_PER_SLOT)}
        rows, errors = views.parse_demand(valid, self.slots, [])
        self.assertEqual((len(rows), errors), (2, []))
        invalid = {'total_1': '-1', 'total_2': str(MAX_PER_SLOT + 1)}
        rows, errors = views.parse_demand(invalid, self.slots, [])
        self.assertEqual((rows, len(errors)), ([], 2))

    def test_tc_u_76_parse_demand_rejects_non_numbers(self):
        """TC-U-76 (ÄK, REQ-04): Text oder Kommazahl ergibt eine Fehlermeldung, keine Zeile."""
        rows, errors = views.parse_demand({'total_1': 'drei', 'total_2': '1,5'}, self.slots, [])
        self.assertEqual(rows, [])
        self.assertEqual(len(errors), 2)
        self.assertIn(f'zwischen 0 und {MAX_PER_SLOT}', errors[0])


class ExpandToMonthTests(SimpleTestCase):
    def setUp(self):
        days = [date(2026, 12, d) for d in range(1, 32)]
        self.slots = [slot(i * 10 + t, day, t) for i, day in enumerate(days) for t in (1, 2)]
        self.by_key = {(s.date, s.template_id): s for s in self.slots}

    def test_tc_u_77_expand_copies_week_input_to_same_weekday_and_template(self):
        """TC-U-77 (ÄK, REQ-04): Montag/Frühschicht wird auf alle Montage übertragen."""
        monday = self.by_key[(date(2026, 12, 7), 1)]
        result = views.expand_to_month([(monday, 2, [])], self.slots)
        self.assertEqual(
            [(s.date.day, s.template_id, total) for s, total, _ in result],
            [(7, 1, 2), (14, 1, 2), (21, 1, 2), (28, 1, 2)],
        )

    def test_tc_u_78_expand_skips_holidays_unless_edited(self):
        """TC-U-78 (ET, RB-03): 25.12. bleibt ohne Bedarf, außer er wurde selbst bearbeitet."""
        friday = self.by_key[(date(2026, 12, 18), 1)]
        days = [s.date.day for s, _, _ in views.expand_to_month([(friday, 1, [])], self.slots)]
        self.assertEqual(days, [4, 11, 18])
        christmas = self.by_key[(date(2026, 12, 25), 1)]
        days = [s.date.day for s, _, _ in views.expand_to_month([(christmas, 1, [])], self.slots)]
        self.assertEqual(days, [4, 11, 18, 25])


class CellSummaryTests(SimpleTestCase):
    def test_tc_u_79_cell_summary_names_missing_and_roles(self):
        """TC-U-79 (ÄK, REQ-09/10): Vornamen, offene Positionen und Rollen werden gezählt."""
        cell = views.cell_summary(
            [
                position('Mia Hansen', 'Verkauf'),
                position('', 'Kasse'),
                position('Tom Weber', 'Verkauf'),
            ]
        )
        self.assertEqual(cell['names'], 'Mia · Tom')
        self.assertEqual(cell['missing'], 1)
        self.assertEqual(cell['roles'], '2 Verkauf')
        self.assertEqual(
            cell['full_names'], 'Mia Hansen: Verkauf; Unbesetzt: Kasse; Tom Weber: Verkauf'
        )

    def test_tc_u_80_cell_summary_empty_cell(self):
        """TC-U-80 (GW): Zelle ohne Positionen ergibt leere Texte und 0 offene Positionen."""
        cell = views.cell_summary([])
        self.assertEqual((cell['names'], cell['missing'], cell['roles']), ('', 0, ''))
