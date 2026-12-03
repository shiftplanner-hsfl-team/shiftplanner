"""Unit-Tests für Hilfsfunktionen und den Zuordnungsalgorithmus in services.py.

Testfälle TC-U-38 bis TC-U-64 aus docs/testing/testfaelle.md (REQ-05, REQ-08, REQ-09,
REQ-14, REQ-15, RB-01). Ohne Datenbank: Monate, Urlaube und Zeilen werden als einfache
Objekte (SimpleNamespace) übergeben; das Datum „heute“ wird über die Einstellung
SHIFTPLANNER_TODAY festgelegt.
"""

from datetime import date, time
from types import SimpleNamespace

from django.test import SimpleTestCase, override_settings

from apps.planning import services
from apps.planning.publications import lead_days
from apps.planning.rules import Shift
from apps.planning.services import (
    PERIOD_CLOSED,
    PERIOD_EXPIRED,
    PERIOD_OPEN,
    PRIORITY_COST,
    SINK,
    SOURCE,
    augment,
    build_graph,
    cheapest_path,
    match_positions,
    relax_edges,
)

FREE = (None, '')  # Position ohne Qualifikationsvorgabe
CASH = (7, 'Kasse')  # Position mit Qualifikation „Kasse“ (ID 7)


def shift(day, start, end):
    """Schicht im November 2026 (2.11. = Montag)."""
    return Shift(date(2026, 11, day), time(start), time(end))


def vacation(start_day, end_day):
    return SimpleNamespace(start=date(2026, 11, start_day), end=date(2026, 11, end_day))


class MonthHelperTests(SimpleTestCase):
    def test_tc_u_38_month_label_in_german(self):
        """TC-U-38 (ÄK): Deutscher Monatsname mit Jahr, unabhängig vom Tag im Monat."""
        cases = [
            (date(2026, 11, 15), 'November 2026'),
            (date(2027, 1, 1), 'Januar 2027'),
            (date(2027, 3, 31), 'März 2027'),
            (date(2026, 12, 31), 'Dezember 2026'),
        ]
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(services.month_label(value), expected)

    def test_tc_u_39_dates_for_month_february_regular_year(self):
        """TC-U-39 (GW): Februar 2026 hat 28 Tage."""
        days = services.dates_for_month(date(2026, 2, 10))
        self.assertEqual(len(days), 28)
        self.assertEqual((days[0], days[-1]), (date(2026, 2, 1), date(2026, 2, 28)))

    def test_tc_u_40_dates_for_month_february_leap_year(self):
        """TC-U-40 (GW): Februar 2028 (Schaltjahr) hat 29 Tage."""
        self.assertEqual(services.dates_for_month(date(2028, 2, 1))[-1], date(2028, 2, 29))

    def test_tc_u_41_dates_for_month_31_days_without_gaps(self):
        """TC-U-41 (ÄK): Dezember 2026 – 31 aufeinanderfolgende Tage."""
        days = services.dates_for_month(date(2026, 12, 1))
        self.assertEqual(len(days), 31)
        self.assertEqual(days, sorted(set(days)))


class PeriodStatusTests(SimpleTestCase):
    @override_settings(SHIFTPLANNER_TODAY='2026-12-03')
    def test_tc_u_42_today_uses_configured_demo_date(self):
        """TC-U-42 (ÄK): Ist SHIFTPLANNER_TODAY gesetzt, liefert today() dieses Datum."""
        self.assertEqual(services.today(), date(2026, 12, 3))

    @override_settings(SHIFTPLANNER_TODAY='2026-12-03')
    def test_tc_u_43_period_without_deadline_is_closed(self):
        """TC-U-43 (ÄK): Ohne Frist ist der Zeitraum nicht geöffnet, Eingabe gesperrt."""
        month = SimpleNamespace(deadline=None)
        self.assertEqual(services.period_status(month), PERIOD_CLOSED)
        self.assertFalse(services.input_open(month))

    @override_settings(SHIFTPLANNER_TODAY='2026-12-03')
    def test_tc_u_44_period_open_until_deadline_inclusive(self):
        """TC-U-44 (GW, REQ-05 AK 3): Am Fristtag selbst ist die Eingabe noch offen."""
        month = SimpleNamespace(deadline=date(2026, 12, 3))
        self.assertEqual(services.period_status(month), PERIOD_OPEN)
        self.assertTrue(services.input_open(month))

    @override_settings(SHIFTPLANNER_TODAY='2026-12-03')
    def test_tc_u_45_period_expired_one_day_after_deadline(self):
        """TC-U-45 (GW, REQ-05 AK 3): Einen Tag nach der Frist ist die Eingabe gesperrt."""
        month = SimpleNamespace(deadline=date(2026, 12, 2))
        self.assertEqual(services.period_status(month), PERIOD_EXPIRED)
        self.assertFalse(services.input_open(month))

    @override_settings(SHIFTPLANNER_TODAY='2026-12-03')
    def test_tc_u_46_lead_days_until_month_start(self):
        """TC-U-46 (GW, REQ-15 AK 1): Vorlauf positiv vor, negativ nach Monatsbeginn."""
        self.assertEqual(lead_days(SimpleNamespace(date=date(2027, 1, 1))), 29)
        self.assertEqual(lead_days(SimpleNamespace(date=date(2026, 12, 17))), 14)
        self.assertEqual(lead_days(SimpleNamespace(date=date(2026, 12, 1))), -2)


class OverlapAndEligibilityTests(SimpleTestCase):
    def test_tc_u_47_overlap_is_symmetric_and_detects_containment(self):
        """TC-U-47 (ÄK): Überschneidung ist symmetrisch; eingeschlossene Schicht zählt."""
        long_shift, inner = shift(2, 8, 20), shift(2, 10, 12)
        self.assertTrue(services.overlaps(long_shift, inner))
        self.assertTrue(services.overlaps(inner, long_shift))

    def test_tc_u_48_same_time_on_different_days_does_not_overlap(self):
        """TC-U-48 (ÄK): Gleiche Uhrzeit an verschiedenen Tagen überschneidet sich nicht."""
        self.assertFalse(services.overlaps(shift(2, 8, 14), shift(3, 8, 14)))

    def test_tc_u_49_vacation_excludes_candidate_including_boundaries(self):
        """TC-U-49 (GW, REQ-14): Urlaub am ersten, letzten und einzigen Tag schließt aus."""
        candidate = shift(4, 8, 14)
        for start, end in [(4, 6), (2, 4), (4, 4)]:
            with self.subTest(vacation=(start, end)):
                self.assertFalse(services.is_eligible(candidate, [], [vacation(start, end)]))

    def test_tc_u_50_vacation_before_or_after_does_not_exclude(self):
        """TC-U-50 (GW, REQ-14): Urlaub bis zum Vortag oder ab dem Folgetag stört nicht."""
        candidate = shift(4, 8, 14)
        vacations = [vacation(1, 3), vacation(5, 9)]
        self.assertTrue(services.is_eligible(candidate, [], vacations))

    def test_tc_u_51_overlapping_assignment_excludes_candidate(self):
        """TC-U-51 (ÄK, REQ-08): Bereits zugewiesene überlappende Schicht schließt aus."""
        self.assertFalse(services.is_eligible(shift(2, 10, 16), [shift(2, 8, 14)], []))

    def test_tc_u_52_arbzg_violation_excludes_candidate(self):
        """TC-U-52 (ÄK, RB-01): Angrenzende Schicht, aber über 10 h am Tag – ausgeschlossen."""
        self.assertFalse(services.is_eligible(shift(2, 18, 21), [shift(2, 8, 18)], []))

    def test_tc_u_53_free_candidate_is_eligible(self):
        """TC-U-53 (ÄK): Ohne Urlaub, Überschneidung und Regelverstoß ist die Person geeignet."""
        self.assertTrue(services.is_eligible(shift(2, 8, 14), [], []))


class FlowNetworkTests(SimpleTestCase):
    def test_tc_u_54_build_graph_edges_and_costs(self):
        """TC-U-54 (ÄK): Quelle → Person → Position → Senke mit Kosten je Priorität."""
        graph = build_graph([FREE, FREE], [[1, 2], [2]], {1: 1, 2: 3})
        self.assertEqual([edge[0] for edge in graph[SOURCE]], [('e', 1), ('e', 2)])
        forward = [(e[0], e[2]) for e in graph[('e', 2)] if e[1] == 1]
        self.assertEqual(forward, [(('p', 0), 101), (('p', 1), 101)])
        self.assertEqual([(e[0], e[1]) for e in graph[('p', 1)] if e[0] == SINK], [(SINK, 1)])

    def test_tc_u_55_every_edge_has_reverse_edge_with_negative_cost(self):
        """TC-U-55 (ÄK): Zu jeder Kante gibt es eine Rückkante mit Kapazität 0 und −Kosten."""
        graph = build_graph([FREE], [[1]], {1: 2})
        for node, edges in graph.items():
            for target, cap, cost, back in edges:
                reverse = graph[target][back]
                with self.subTest(edge=(node, target)):
                    self.assertEqual(reverse[0], node)
                    self.assertEqual(reverse[2], -cost)
                    self.assertEqual(cap + reverse[1], 1)

    def test_tc_u_56_priority_costs_prefer_more_priority_1(self):
        """TC-U-56 (GW, REQ-08): Ein verlorenes P1 wiegt schwerer als 30 Wechsel P2 → P3."""
        self.assertLess(PRIORITY_COST[1], PRIORITY_COST[2])
        self.assertLess(PRIORITY_COST[2], PRIORITY_COST[3])
        self.assertGreater(
            PRIORITY_COST[2] - PRIORITY_COST[1], 30 * (PRIORITY_COST[3] - PRIORITY_COST[2])
        )

    def test_tc_u_57_cheapest_path_none_without_candidates(self):
        """TC-U-57 (ÄK): Ohne Kandidaten ist die Senke nicht erreichbar."""
        self.assertIsNone(cheapest_path(build_graph([FREE], [[]], {})))

    def test_tc_u_58_cheapest_path_uses_priority_1_person(self):
        """TC-U-58 (ÄK): Der günstigste Pfad führt über die Person mit Priorität 1."""
        previous = cheapest_path(build_graph([FREE], [[1, 2]], {1: 3, 2: 1}))
        position, _ = previous[SINK]
        self.assertEqual(previous[position][0], ('e', 2))

    def test_tc_u_59_relax_edges_reports_changes_until_stable(self):
        """TC-U-59 (ÄK): relax_edges meldet Verbesserungen, danach keine mehr."""
        graph = build_graph([FREE], [[1]], {1: 2})
        distances, previous = {SOURCE: 0}, {}
        self.assertTrue(relax_edges(graph, distances, previous))
        while relax_edges(graph, distances, previous):
            pass
        self.assertFalse(relax_edges(graph, distances, previous))
        self.assertEqual(distances[SINK], PRIORITY_COST[2])

    def test_tc_u_60_augment_uses_capacity_once(self):
        """TC-U-60 (ÄK): Nach einer Flusseinheit ist die einzige Position belegt."""
        graph = build_graph([FREE], [[1]], {1: 1})
        augment(graph, cheapest_path(graph))
        source_edge = graph[SOURCE][0]
        self.assertEqual(source_edge[1], 0)
        self.assertEqual(graph[('e', 1)][source_edge[3]][1], 1)
        self.assertIsNone(cheapest_path(graph))


class MatchPositionTests(SimpleTestCase):
    def test_tc_u_61_qualified_person_goes_to_qualified_position(self):
        """TC-U-61 (ÄK, REQ-09): Nur Person 2 hat „Kasse“ – sie besetzt die Kasse."""
        result = match_positions([CASH, FREE], [[2], [1, 2]], {1: 1, 2: 1})
        self.assertEqual(result, {0: 2, 1: 1})

    def test_tc_u_62_filling_more_positions_beats_priority(self):
        """TC-U-62 (ET, REQ-08): Lieber beide Positionen besetzen als nur eine mit P1."""
        result = match_positions([FREE, FREE], [[1, 2], [1]], {1: 1, 2: 3})
        self.assertEqual(result, {0: 2, 1: 1})

    def test_tc_u_63_priority_2_wins_over_priority_3(self):
        """TC-U-63 (ET, REQ-08): Bei einer Position gewinnt Priorität 2 gegen 3."""
        self.assertEqual(match_positions([FREE], [[1, 2]], {1: 3, 2: 2}), {0: 2})

    def test_tc_u_64_no_positions_give_empty_result(self):
        """TC-U-64 (GW): Ohne Positionen bleibt das Ergebnis leer."""
        self.assertEqual(match_positions([], [], {1: 1}), {})
