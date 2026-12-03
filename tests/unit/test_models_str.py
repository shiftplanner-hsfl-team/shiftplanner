"""Unit-Tests für die Textdarstellung der Modelle (models.py) ohne Datenbank.

Testfälle TC-U-103 bis TC-U-106 aus docs/testing/testfaelle.md (REQ-09, REQ-10, REQ-22).
Die Textdarstellung erscheint in der Django-Administration und in Meldungen; besonders
„Unbesetzt“ (REQ-09) muss eindeutig lesbar sein. Die Objekte werden nicht gespeichert.
"""

from datetime import date, time

from django.test import SimpleTestCase

from apps.planning.models import (
    Assignment,
    Company,
    Month,
    MonthDay,
    PublishedAssignment,
    ShiftTemplate,
    Slot,
)

COMPANY = Company(pk=1, name='Testbetrieb', slug='test')


class ModelTextTests(SimpleTestCase):
    def test_tc_u_103_assignment_shows_person_or_unbesetzt(self):
        """TC-U-103 (ÄK, REQ-09): Position zeigt Namen bzw. „Unbesetzt“."""
        base = dict(date=date(2026, 12, 7), shift_name='Frühschicht', role='Kasse')
        self.assertEqual(
            str(Assignment(employee_name='Mia Hansen', **base)),
            '07.12. Frühschicht · Kasse: Mia Hansen',
        )
        self.assertEqual(str(Assignment(**base)), '07.12. Frühschicht · Kasse: Unbesetzt')

    def test_tc_u_104_published_assignment_text(self):
        """TC-U-104 (ÄK, REQ-10): Veröffentlichte Position mit Namen bzw. „Unbesetzt“."""
        base = dict(date=date(2026, 12, 7), shift_name='Spätschicht')
        self.assertEqual(
            str(PublishedAssignment(employee_name='Tom Weber', **base)),
            '07.12. Spätschicht: Tom Weber',
        )
        self.assertEqual(str(PublishedAssignment(**base)), '07.12. Spätschicht: Unbesetzt')

    def test_tc_u_105_month_and_month_day_text(self):
        """TC-U-105 (ÄK, REQ-22): Monat als MM/JJJJ, Ausnahmetag mit Öffnungsstatus."""
        month = Month(company=COMPANY, date=date(2026, 12, 1))
        self.assertEqual(str(month), '12/2026')
        self.assertEqual(
            str(MonthDay(month=month, date=date(2026, 12, 20), is_open=True)),
            '20.12.2026: geöffnet',
        )
        self.assertEqual(
            str(MonthDay(month=month, date=date(2026, 12, 6), is_open=False)),
            '06.12.2026: geschlossen',
        )

    def test_tc_u_106_slot_text_combines_date_and_template(self):
        """TC-U-106 (ÄK): Slot = Datum + Schichtvorlage."""
        template = ShiftTemplate(company=COMPANY, name='Frühschicht', start=time(8), end=time(14))
        self.assertEqual(
            str(Slot(date=date(2026, 12, 7), template=template)), '07.12.2026 Frühschicht'
        )
