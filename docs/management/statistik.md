# Projektstatistik ShiftPlanner

Erzeugt mit `tools/projektstatistik.py` aus `origin/main` (letzter Commit 33079fb, 15.12.2026 20:57). Merge-Commits sind in 1 und 3 nicht enthalten; Binärdateien (Bilder, PDF) zählen nicht als Zeilen.

## 1 Commits und Zeilen je Person

| Person | Commits | Anteil | Tage mit Commits | Zeilen hinzugefügt | Zeilen gelöscht | Merges (integrierte PRs) |
|---|---|---|---|---|---|---|
| Asif | 19 | 18 % | 4 | 4.385 | 113 | 20 |
| Bennet | 39 | 38 % | 11 | 6.167 | 407 | 28 |
| Anil | 6 | 6 % | 4 | 744 | 24 | 7 |
| Mahdi | 9 | 9 % | 5 | 491 | 46 | 6 |
| Claude (KI, über Asifs Konto) | 30 | 29 % | 6 | 6.382 | 782 | 1 |

## 2 Commits je Kalenderwoche und Person

| Woche | Asif | Bennet | Anil | Mahdi | Claude (KI, über Asifs Konto) | Summe |
|---|---|---|---|---|---|---|
| KW 43 | – | 14 | – | – | – | 14 |
| KW 44 | – | 2 | 1 | 5 | – | 8 |
| KW 45 | – | – | – | – | – | 0 |
| KW 46 | 3 | 10 | 2 | – | 13 | 28 |
| KW 47 | – | 2 | 2 | – | 2 | 6 |
| KW 48 | 3 | 2 | – | – | 9 | 14 |
| KW 49 | – | 4 | 1 | 2 | 5 | 12 |
| KW 50 | 6 | 5 | – | 1 | 1 | 13 |
| KW 51 | 7 | – | – | 1 | – | 8 |

Wochen ohne Commit: KW 45.

## 3 Codezuwachs über die Zeit (Zeilen, kumuliert am Ende der Woche)

| Woche | Anwendungscode | Tests | Dokumentation | Konfiguration | Summe |
|---|---|---|---|---|---|
| KW 43 | 1.203 | 391 | 345 | 474 | 2.413 |
| KW 44 | 1.203 | 391 | 746 | 474 | 2.814 |
| KW 45 | 1.203 | 391 | 746 | 474 | 2.814 |
| KW 46 | 3.724 | 1.544 | 1.394 | 549 | 7.211 |
| KW 47 | 4.183 | 3.285 | 1.460 | 564 | 9.492 |
| KW 48 | 4.202 | 3.649 | 2.396 | 564 | 10.811 |
| KW 49 | 4.338 | 5.286 | 2.590 | 564 | 12.778 |
| KW 50 | 4.656 | 5.509 | 5.864 | 562 | 16.591 |
| KW 51 | 4.656 | 5.652 | 5.927 | 562 | 16.797 |

![Codezuwachs je Kalenderwoche](codezuwachs.png)

## 4 Hauptbeitragende je Datei (heutiger Stand, `git blame`)

| Person | Dateien als Hauptbeitragende/r | davon Zeilen |
|---|---|---|
| Asif | 13 | 4.157 |
| Bennet | 69 | 4.407 |
| Anil | 7 | 684 |
| Mahdi | 1 | 51 |
| Claude (KI, über Asifs Konto) | 29 | 4.437 |

### Je Datei

| Datei | Hauptbeitragende/r | Anteil der Zeilen |
|---|---|---|
| `.github/ISSUE_TEMPLATE/anforderung.yml` | Bennet | 100 % von 33 |
| `.github/ISSUE_TEMPLATE/bug.yml` | Bennet | 100 % von 18 |
| `.github/pull_request_template.md` | Bennet | 90 % von 10 |
| `.github/workflows/tests.yml` | Bennet | 76 % von 72 |
| `CONTRIBUTING.md` | Claude (KI, über Asifs Konto) | 93 % von 86 |
| `README.md` | Bennet | 88 % von 178 |
| `apps/__init__.py` | Bennet | 100 % von 1 |
| `apps/planning/__init__.py` | Bennet | 100 % von 1 |
| `apps/planning/admin.py` | Bennet | 62 % von 16 |
| `apps/planning/apps.py` | Bennet | 64 % von 11 |
| `apps/planning/autofill.py` | Bennet | 100 % von 100 |
| `apps/planning/corrections.py` | Bennet | 100 % von 175 |
| `apps/planning/forms.py` | Claude (KI, über Asifs Konto) | 54 % von 307 |
| `apps/planning/management/commands/prepare_usertests.py` | Claude (KI, über Asifs Konto) | 71 % von 188 |
| `apps/planning/management/commands/seed_demo.py` | Claude (KI, über Asifs Konto) | 58 % von 139 |
| `apps/planning/management/commands/seed_test_companies.py` | Bennet | 100 % von 45 |
| `apps/planning/migrations/0001_initial.py` | Bennet | 100 % von 165 |
| `apps/planning/migrations/0002_month_deadline.py` | Claude (KI, über Asifs Konto) | 100 % von 18 |
| `apps/planning/migrations/0003_employee_contract.py` | Claude (KI, über Asifs Konto) | 100 % von 41 |
| `apps/planning/migrations/0004_opening_days.py` | Claude (KI, über Asifs Konto) | 100 % von 53 |
| `apps/planning/migrations/0005_published_plans.py` | Bennet | 100 % von 55 |
| `apps/planning/migrations/0006_publication_input_revision.py` | Bennet | 100 % von 18 |
| `apps/planning/migrations/0007_company_isolation.py` | Bennet | 100 % von 119 |
| `apps/planning/models.py` | Bennet | 63 % von 341 |
| `apps/planning/publications.py` | Bennet | 90 % von 199 |
| `apps/planning/rules.py` | Claude (KI, über Asifs Konto) | 100 % von 223 |
| `apps/planning/services.py` | Claude (KI, über Asifs Konto) | 81 % von 579 |
| `apps/planning/static/planning/app.css` | Bennet | 100 % von 90 |
| `apps/planning/static/planning/app.js` | Bennet | 100 % von 52 |
| `apps/planning/static/planning/fonts/OFL.txt` | Bennet | 100 % von 93 |
| `apps/planning/templates/planning/403.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/availability.html` | Claude (KI, über Asifs Konto) | 100 % von 2 |
| `apps/planning/templates/planning/availability_overview.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/base.html` | Bennet | 96 % von 24 |
| `apps/planning/templates/planning/correction.html` | Bennet | 100 % von 8 |
| `apps/planning/templates/planning/dashboard.html` | Bennet | 100 % von 10 |
| `apps/planning/templates/planning/demand.html` | Claude (KI, über Asifs Konto) | 50 % von 2 |
| `apps/planning/templates/planning/employee_home.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/employee_plan.html` | Bennet | 100 % von 10 |
| `apps/planning/templates/planning/employees.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/generate.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/login.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/month_picker.html` | Bennet | 100 % von 11 |
| `apps/planning/templates/planning/monthbar.html` | Bennet | 100 % von 13 |
| `apps/planning/templates/planning/plan.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/publish.html` | Bennet | 92 % von 13 |
| `apps/planning/templates/planning/qualifications.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/steps.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/templates.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/unfilled.html` | Bennet | 100 % von 1 |
| `apps/planning/templates/planning/week_navigation.html` | Bennet | 100 % von 13 |
| `apps/planning/templatetags/planning_extras.py` | Claude (KI, über Asifs Konto) | 100 % von 20 |
| `apps/planning/test_companies.py` | Bennet | 100 % von 285 |
| `apps/planning/tests.py` | Bennet | 53 % von 1531 |
| `apps/planning/views.py` | Claude (KI, über Asifs Konto) | 54 % von 1050 |
| `docs/changes/2026-11-10-plan-workflow.md` | Bennet | 100 % von 140 |
| `docs/changes/2026-11-18-nutzertest-vorbereitung.md` | Bennet | 100 % von 43 |
| `docs/changes/2026-11-18-testunternehmen.md` | Bennet | 100 % von 48 |
| `docs/design/aktivitaet_monatsablauf.puml` | Bennet | 86 % von 120 |
| `docs/design/architektur.md` | Bennet | 56 % von 258 |
| `docs/design/er_diagramm.puml` | Claude (KI, über Asifs Konto) | 34 % von 234 |
| `docs/design/klassen.puml` | Bennet | 36 % von 172 |
| `docs/design/komponenten.puml` | Bennet | 64 % von 72 |
| `docs/design/sequenz_plan_erzeugen.puml` | Bennet | 77 % von 78 |
| `docs/design/use_case.puml` | Bennet | 59 % von 51 |
| `docs/design/verteilung.puml` | Mahdi | 100 % von 51 |
| `docs/feedback/feedback.md` | Claude (KI, über Asifs Konto) | 78 % von 216 |
| `docs/management/management.md` | Asif | 61 % von 88 |
| `docs/management/statistik.md` | Asif | 100 % von 167 |
| `docs/requirements/anforderungen.md` | Asif | 100 % von 2966 |
| `docs/requirements/mvp.md` | Asif | 68 % von 85 |
| `docs/testing/nutzertests/aufgaben_mitarbeitende.md` | Asif | 89 % von 54 |
| `docs/testing/nutzertests/aufgaben_planung.md` | Asif | 73 % von 88 |
| `docs/testing/nutzertests/auswertung_vorlage.md` | Asif | 100 % von 48 |
| `docs/testing/nutzertests/ergebnisse_p5.md` | Asif | 80 % von 79 |
| `docs/testing/nutzertests/ergebnisse_p6.md` | Claude (KI, über Asifs Konto) | 100 % von 80 |
| `docs/testing/nutzertests/testplan_nutzertests.md` | Claude (KI, über Asifs Konto) | 70 % von 90 |
| `docs/testing/prototyp.md` | Bennet | 100 % von 59 |
| `docs/testing/review_diagramme.md` | Anil | 91 % von 23 |
| `docs/testing/review_ergebnisse_p5.md` | Asif | 74 % von 113 |
| `docs/testing/review_ergebnisse_p6.md` | Anil | 100 % von 52 |
| `docs/testing/review_ergebnisse_p7.md` | Asif | 100 % von 62 |
| `docs/testing/review_pr1.md` | Anil | 96 % von 46 |
| `docs/testing/review_richtlinie.md` | Asif | 100 % von 139 |
| `docs/testing/testfaelle.md` | Anil | 58 % von 532 |
| `docs/testing/testkonzept.md` | Anil | 98 % von 123 |
| `docs/testing/teststand_p4.md` | Anil | 100 % von 44 |
| `docs/testing/teststand_p5.md` | Claude (KI, über Asifs Konto) | 100 % von 100 |
| `docs/testing/teststand_p6.md` | Anil | 84 % von 110 |
| `docs/testing/teststand_p7.md` | Asif | 100 % von 118 |
| `manage.py` | Bennet | 87 % von 23 |
| `pyproject.toml` | Claude (KI, über Asifs Konto) | 98 % von 54 |
| `render.yaml` | Bennet | 100 % von 26 |
| `requirements-dev.txt` | Bennet | 50 % von 4 |
| `requirements.txt` | Bennet | 100 % von 7 |
| `shiftplanner/asgi.py` | Bennet | 93 % von 15 |
| `shiftplanner/settings.py` | Bennet | 89 % von 158 |
| `shiftplanner/urls.py` | Bennet | 70 % von 40 |
| `shiftplanner/wsgi.py` | Bennet | 93 % von 15 |
| `start.sh` | Bennet | 100 % von 10 |
| `tests/acceptance/test_akzeptanz.py` | Claude (KI, über Asifs Konto) | 97 % von 775 |
| `tests/acceptance/test_month_selection.py` | Bennet | 100 % von 28 |
| `tests/acceptance/test_next_steps.py` | Bennet | 100 % von 79 |
| `tests/acceptance/test_pluralization.py` | Bennet | 100 % von 78 |
| `tests/postgres_settings.py` | Bennet | 100 % von 16 |
| `tests/ui/test_browser.py` | Bennet | 94 % von 311 |
| `tests/ui/test_month_navigation.py` | Bennet | 100 % von 37 |
| `tests/ui/test_week_navigation.py` | Bennet | 100 % von 55 |
| `tests/unit/test_autofill_corrections.py` | Claude (KI, über Asifs Konto) | 100 % von 174 |
| `tests/unit/test_forms.py` | Claude (KI, über Asifs Konto) | 100 % von 130 |
| `tests/unit/test_matching.py` | Claude (KI, über Asifs Konto) | 100 % von 51 |
| `tests/unit/test_models_str.py` | Claude (KI, über Asifs Konto) | 100 % von 62 |
| `tests/unit/test_month_navigation.py` | Bennet | 100 % von 24 |
| `tests/unit/test_rules.py` | Claude (KI, über Asifs Konto) | 100 % von 103 |
| `tests/unit/test_rules_helpers.py` | Claude (KI, über Asifs Konto) | 100 % von 133 |
| `tests/unit/test_services_helpers.py` | Claude (KI, über Asifs Konto) | 100 % von 221 |
| `tests/unit/test_timetable_and_state.py` | Claude (KI, über Asifs Konto) | 100 % von 225 |
| `tests/unit/test_view_helpers.py` | Claude (KI, über Asifs Konto) | 100 % von 189 |
| `tools/projektstatistik.py` | Asif | 100 % von 286 |
