"""Bereitet die Demo für die Akzeptanztests mit Nutzenden vor (TC-M, Testplan Abschnitt 3)."""

from datetime import date

from django.conf import settings
from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.planning.models import (
    Availability,
    CompanyAccount,
    Employee,
    Month,
    Plan,
    PublishedPlan,
    Slot,
    Submission,
)
from apps.planning.publications import publication_preview, publish_plan
from apps.planning.services import ensure_slots, generate_plan, set_deadline

# Planungsmonat → (Abgabefrist, Login der Testperson, die selbst abgibt).
# Dezember/Januar: Durchgang P5. Februar bis April: Durchgang P6 (Testplan v2.0, Abschnitt 2),
# je ein unberührter Monat pro Betrieb; die Frist liegt nach dem Testwochenende 05.–07.12.2026.
P6_DEADLINE = date(2026, 12, 8)
TEST_MONTHS = {
    date(2026, 12, 1): (date(2026, 11, 30), 'mia.hansen'),
    date(2027, 1, 1): (date(2026, 12, 15), 'tom.weber'),
    date(2027, 2, 1): (P6_DEADLINE, 'mia.hansen'),
    date(2027, 3, 1): (P6_DEADLINE, 'tom.weber'),
    date(2027, 4, 1): (P6_DEADLINE, 'lina.schulz'),
}
# Je Monat eine bewusst unbesetzbare Spätschicht (außerhalb der Aufgabenwoche von M1),
# damit Aufgabe P2 eine Lücke zum manuellen Schließen findet (wie 06.11. in seed_demo).
GAP_DAYS = {
    date(2026, 12, 1): date(2026, 12, 18),
    date(2027, 1, 1): date(2027, 1, 15),
    date(2027, 2, 1): date(2027, 2, 12),
    date(2027, 3, 1): date(2027, 3, 12),
    date(2027, 4, 1): date(2027, 4, 16),
}
# Eigene Planungskonten je Planungsperson im Nutzertest P6 (Lehre aus P5: kein geteiltes Konto).
P6_PLANNERS = ['planung1', 'planung2', 'planung3']
DEMO_PASSWORD = 'ShiftDemo2026!'
SHIFT_INDEX = {'Frühschicht': 0, 'Tagschicht': 1, 'Spätschicht': 2}


class Command(BaseCommand):
    """Management-Befehl ``prepare_usertests``: Demo für die Tests mit Nutzenden vorbereiten.

    Idempotent: Bereits vorhandene Testmonate werden nicht verändert, damit ein Neustart
    der Demo (z. B. auf Render) laufende Tests nicht überschreibt.
    """

    help = 'Novemberplan veröffentlichen, Testmonate 12/2026–04/2027 und Planungskonten anlegen.'

    @transaction.atomic
    def handle(self, *args, **options):
        """Veröffentlicht den Novemberplan und legt Planungskonten und Testmonate an.

        Raises:
            CommandError: Wenn weder Debug- noch Demo-Modus aktiv ist oder die Demodaten fehlen.
        """
        if not (settings.DEBUG or getattr(settings, 'PUBLIC_DEMO', False)):
            raise CommandError('Nur im Debug- oder Demo-Modus erlaubt.')
        planner = User.objects.filter(username='nora.krueger@example.com').first()
        scope = self.company_scope(planner) if planner else {}
        november = Month.objects.filter(date=date(2026, 11, 1), **scope).first()
        if planner is None or november is None:
            raise CommandError('Bitte zuerst seed_demo ausführen.')
        self.publish_november(november, planner)
        self.ensure_planners(planner)
        for month_date, (deadline, tester) in TEST_MONTHS.items():
            self.prepare_month(month_date, deadline, tester, scope)

    def publish_november(self, november, planner):
        """Erzeugt und veröffentlicht den Novemberplan, falls noch nicht veröffentlicht."""
        if PublishedPlan.objects.filter(month=november).exists():
            self.stdout.write('November: bereits veröffentlicht, unverändert.')
            return
        if not Plan.objects.filter(month=november).exists():
            generate_plan(november, allow_incomplete=True)
        preview = publication_preview(november)
        publish_plan(november, planner, preview['state'], acknowledge=True)
        self.stdout.write('November: Plan veröffentlicht; bestehende Einteilungen erhalten.')

    def ensure_planners(self, planner):
        """Legt die Planungskonten für den Nutzertest P6 im Demobetrieb an.

        Bestehende Konten (und ihre Kennwörter) bleiben unverändert.

        Args:
            planner: Bestehendes Demo-Planungskonto, dessen Betrieb übernommen wird.

        Raises:
            CommandError: Wenn ein Anmeldename bereits einem anderen Betrieb gehört.
        """
        group, _ = Group.objects.get_or_create(name='Planung')
        company_id = getattr(getattr(planner, 'companyaccount', None), 'company_id', None)
        for number, login in enumerate(P6_PLANNERS, start=1):
            email = f'{login}@example.com'
            user, created = User.objects.get_or_create(
                username=email,
                defaults={'email': email, 'first_name': 'Planung', 'last_name': str(number)},
            )
            if created:
                user.set_password(DEMO_PASSWORD)
                user.save(update_fields=['password'])
                if company_id is not None:
                    CompanyAccount.objects.create(user=user, company_id=company_id)
            account = getattr(user, 'companyaccount', None)
            if company_id is not None and (account is None or account.company_id != company_id):
                raise CommandError(f'Der Anmeldename {email} gehört nicht zum Demobetrieb.')
            user.groups.add(group)
        self.stdout.write('Planungskonten planung1–3 bereit.')

    def prepare_month(self, month_date, deadline, tester, scope):
        """Legt einen Testmonat mit Frist und Abgaben aller außer der Testperson an."""
        month, created = Month.objects.get_or_create(date=month_date, **scope)
        month = Month.objects.select_for_update().get(pk=month.pk)
        if not created and not self.untouched_month(month):
            self.stdout.write(f'{month_date:%m/%Y}: bereits benutzt oder geöffnet, unverändert.')
            return
        ensure_slots(month)
        set_deadline(month, deadline)
        slots = list(Slot.objects.filter(month=month).select_related('template'))
        employees = list(Employee.objects.filter(**scope).select_related('user').order_by('pk'))
        for index, employee in enumerate(employees):
            is_tester = employee.user.username == f'{tester}@example.com'
            Submission.objects.create(employee=employee, month=month, submitted=not is_tester)
            if is_tester:
                continue
            Availability.objects.bulk_create(
                Availability(employee=employee, slot=slot, priority=self.priority(index, slot))
                for slot in slots
            )
        self.stdout.write(f'{month_date:%m/%Y}: Frist {deadline:%d.%m.%Y}, ohne Bedarf angelegt.')

    @staticmethod
    def company_scope(planner):
        """Begrenzt die Vorbereitung auf den Demobetrieb des Planungskontos.

        Args:
            planner: Bestehendes Demo-Planungskonto.

        Returns:
            Unternehmensfilter; vor Einführung der Betriebstrennung ein leerer Filter.

        Raises:
            CommandError: Wenn ein Konto in der getrennten Version keine Zuordnung hat.
        """
        if not hasattr(Month, 'company'):
            return {}
        account = getattr(planner, 'companyaccount', None)
        if account is None:
            raise CommandError('Demokonto ohne Unternehmenszuordnung; Vorbereitung abgebrochen.')
        return {'company_id': account.company_id}

    @staticmethod
    def untouched_month(month):
        """Erkennt einen lediglich durch die Monatsauswahl angelegten leeren Monat.

        Args:
            month: Bestehender Planungsmonat.

        Returns:
            True nur ohne Frist, Bedarf, Abgaben, Verfügbarkeiten oder Pläne.
        """
        if month.deadline is not None or month.demand_saved or month.revision:
            return False
        contents = [
            Slot.objects.filter(month=month, total__gt=0),
            Availability.objects.filter(slot__month=month),
            Submission.objects.filter(month=month),
            Plan.objects.filter(month=month),
            PublishedPlan.objects.filter(month=month),
            month.day_exceptions.all(),
        ]
        return month.open_weekdays == '012345' and not any(q.exists() for q in contents)

    @staticmethod
    def priority(index, slot):
        """Deterministische Demo-Priorität; die Lückenschicht erhält überall 0."""
        shift = SHIFT_INDEX.get(slot.template.name, 0)
        if slot.date == GAP_DAYS.get(slot.month.date) and shift == 2:
            return 0
        return (index + slot.date.day + shift) % 4
