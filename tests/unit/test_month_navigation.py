"""Prüft die Monatsauswahl und ihre Grenzen."""

from datetime import date

from django.test import SimpleTestCase

from apps.planning.views import month_navigation


class MonthNavigationTests(SimpleTestCase):
    def test_month_options_cover_allowed_range(self):
        options = month_navigation(date(2026, 11, 1))['month_options']
        self.assertEqual(len(options), 81 * 12)
        self.assertEqual(options[0], ('2020-01', 'Januar 2020'))
        self.assertEqual(options[-1], ('2100-12', 'Dezember 2100'))

    def test_boundaries_do_not_offer_out_of_range_months(self):
        self.assertIsNone(month_navigation(date(2020, 1, 1))['previous_month'])
        self.assertIsNone(month_navigation(date(2100, 12, 1))['next_month'])

    def test_navigation_crosses_year_boundary(self):
        navigation = month_navigation(date(2027, 1, 1))
        self.assertEqual(navigation['previous_month'], '2026-12')
        self.assertEqual(navigation['next_month'], '2027-02')
