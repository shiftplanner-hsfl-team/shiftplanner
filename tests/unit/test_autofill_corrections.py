"""Unit-Tests für automatisches Auffüllen (autofill.py) und manuelle Korrektur (corrections.py).

Testfälle TC-U-91 bis TC-U-102 aus docs/testing/testfaelle.md (REQ-08, REQ-09, REQ-11,
REQ-14, RB-01). Positionen und Personen sind einfache Testobjekte; die Datenbankabfragen
für weiche Hinweise in ``correction_messages`` werden durch Testdoubles ersetzt, damit nur
die Logik der Methode geprüft wird.
"""

from collections import defaultdict
from datetime import date, time
from types import SimpleNamespace
from unittest import mock

from django.test import SimpleTestCase

from apps.planning import corrections
from apps.planning.autofill import fill_slot
from apps.planning.rules import Shift

DAY = date(2026, 12, 7)


class Person(SimpleNamespace):
    """Testperson mit Anzeigename wie ``Employee.__str__``."""

    def __str__(self):
        return self.name


MIA = Person(pk=1, name='Mia Hansen', user=SimpleNamespace(is_active=True))
TOM = Person(pk=2, name='Tom Weber', user=SimpleNamespace(is_active=True))
EX = Person(pk=3, name='Ex Kollege', user=SimpleNamespace(is_active=False))


def row(role='Ohne Vorgabe', start=8, end=14, employee=None, pk=10):
    return SimpleNamespace(
        pk=pk,
        date=DAY,
        start=time(start),
        end=time(end),
        role=role,
        shift_name='Frühschicht',
        employee=employee,
        employee_id=employee.pk if employee else None,
        employee_name=str(employee) if employee else '',
        priority=None,
        slot='slot',
        plan=SimpleNamespace(month='month'),
    )


class FillSlotTests(SimpleTestCase):
    def setUp(self):
        self.employees = {1: MIA, 2: TOM}
        self.qualifications = {1: set(), 2: {'Kasse'}}
        self.vacations = defaultdict(list)
        self.busy = defaultdict(list)

    def fill(self, rows, available):
        return fill_slot(
            rows, available, self.employees, self.qualifications, self.vacations, self.busy
        )

    def test_tc_u_91_fill_slot_assigns_priority_1_and_updates_row(self):
        """TC-U-91 (ÄK, REQ-08): Freie Position geht an Priorität 1; Zeile wird ergänzt."""
        free = row()
        changed = self.fill([free], {1: 1, 2: 3})
        self.assertEqual(changed, [free])
        self.assertEqual(
            (free.employee, free.employee_name, free.priority), (MIA, 'Mia Hansen', 1)
        )
        self.assertEqual(self.busy[1], [Shift(DAY, time(8), time(14))])

    def test_tc_u_92_fill_slot_skips_person_on_vacation(self):
        """TC-U-92 (ÄK, REQ-14): Person im Urlaub wird übergangen."""
        self.vacations[1] = [SimpleNamespace(start=DAY, end=DAY)]
        free = row()
        self.fill([free], {1: 1, 2: 3})
        self.assertEqual(free.employee, TOM)

    def test_tc_u_93_fill_slot_respects_required_qualification(self):
        """TC-U-93 (ÄK, REQ-09): Kassenposition nur für qualifizierte Person, trotz Prio 3."""
        cash = row(role='Kasse')
        self.fill([cash], {1: 1, 2: 3})
        self.assertEqual((cash.employee, cash.priority), (TOM, 3))

    def test_tc_u_94_fill_slot_ignores_inactive_or_busy_people(self):
        """TC-U-94 (ÄK, REQ-08): Inaktive und bereits belegte Personen fehlen."""
        self.busy[2] = [Shift(DAY, time(10), time(16))]
        free = row()
        self.assertEqual(self.fill([free], {2: 1, 9: 1}), [])
        self.assertIsNone(free.employee)

    def test_tc_u_95_fill_slot_does_not_double_book(self):
        """TC-U-95 (GW, REQ-08): Zwei Positionen, eine Person – nur eine Position besetzt."""
        rows = [row(pk=10), row(pk=11)]
        changed = self.fill(rows, {1: 1})
        self.assertEqual(len(changed), 1)
        self.assertEqual(len(self.busy[1]), 1)


class CorrectionChangesTests(SimpleTestCase):
    def test_tc_u_96_clear_position_without_employee(self):
        """TC-U-96 (ÄK, REQ-11): Ohne Auswahl wird die Position geleert."""
        first = row(employee=MIA)
        self.assertEqual(
            corrections.correction_changes({10: first}, 10, None, None), [(first, None)]
        )

    def test_tc_u_97_swap_exchanges_people(self):
        """TC-U-97 (ÄK, REQ-11): Tausch zweier Positionen vertauscht die Personen."""
        first, second = row(employee=MIA, pk=10), row(employee=TOM, pk=11)
        changes = corrections.correction_changes({10: first, 11: second}, 10, None, 11)
        self.assertEqual(changes, [(first, TOM), (second, MIA)])

    def test_tc_u_98_swap_with_inactive_person_is_rejected(self):
        """TC-U-98 (ET, REQ-11): Tausch mit einer inaktiven Person ist nicht möglich."""
        first, second = row(employee=MIA, pk=10), row(employee=EX, pk=11)
        with self.assertRaisesMessage(ValueError, 'inaktiven Person'):
            corrections.correction_changes({10: first, 11: second}, 10, None, 11)


@mock.patch.multiple(
    corrections,
    Availability=mock.DEFAULT,
    Submission=mock.DEFAULT,
    Vacation=mock.DEFAULT,
    Need=mock.DEFAULT,
)
class CorrectionMessagesTests(SimpleTestCase):
    @staticmethod
    def configure(availability_priority=1, on_vacation=False, **doubles):
        doubles['Availability'].objects.filter.return_value.first.return_value = SimpleNamespace(
            priority=availability_priority
        )
        doubles['Submission'].objects.filter.return_value.exists.return_value = True
        doubles['Vacation'].objects.filter.return_value.exists.return_value = on_vacation
        doubles['Need'].objects.filter.return_value.filter.return_value.exists.return_value = True

    def test_tc_u_99_no_employee_gives_no_messages(self, **doubles):
        """TC-U-99 (ÄK, REQ-11): Position leeren erzeugt weder Fehler noch Hinweise."""
        self.assertEqual(corrections.correction_messages(row(), None, []), ([], []))

    def test_tc_u_100_overlap_blocks_correction(self, **doubles):
        """TC-U-100 (ET, REQ-11): Überschneidung mit eigener Schicht ist ein harter Fehler."""
        self.configure(**doubles)
        other = row(start=10, end=12, employee=MIA, pk=11)
        errors, warnings = corrections.correction_messages(row(start=8, end=12), MIA, [other])
        self.assertEqual(
            errors,
            ['Mia Hansen: 07.12.2026 Frühschicht: Überschneidung mit einer anderen Schicht.'],
        )
        self.assertEqual(warnings, [])

    def test_tc_u_101_arbzg_violation_blocks_correction(self, **doubles):
        """TC-U-101 (ET, REQ-11, RB-01): Mehr als 10 h am Tag ist ein harter Fehler."""
        self.configure(**doubles)
        morning = row(start=6, end=14, employee=MIA, pk=11)
        errors, _ = corrections.correction_messages(row(start=14, end=19), MIA, [morning])
        self.assertEqual(len(errors), 1)
        self.assertIn('§ 3 ArbZG', errors[0])

    def test_tc_u_102_soft_warnings_priority_3_and_vacation(self, **doubles):
        """TC-U-102 (ÄK, REQ-11): Priorität 3 und Urlaub sind nur bestätigbare Hinweise."""
        self.configure(availability_priority=3, on_vacation=True, **doubles)
        errors, warnings = corrections.correction_messages(row(), MIA, [])
        self.assertEqual(errors, [])
        self.assertEqual(
            warnings,
            [
                'Mia Hansen: 07.12.2026 Frühschicht: Nur wenn nötig verfügbar (Priorität 3).',
                'Mia Hansen: 07.12.2026 Frühschicht: Urlaub ist eingetragen.',
            ],
        )
