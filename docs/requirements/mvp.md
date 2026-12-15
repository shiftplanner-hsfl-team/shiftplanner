# Umsetzungsstand und Rückverfolgbarkeit Anforderung → Code → Test

Stand: 15.12.2026 (Abschluss, P7). Grundlage: Anforderungsdokument, Abschlussversion zu P7
(REQ-01 bis REQ-26, QR-01 bis QR-07, RB-01 bis RB-04, UC-01 bis UC-07) und Feedback-Dokumentation
(`docs/feedback/feedback.md`). Komponententests in `apps/planning/tests.py`, Unit-Tests in `tests/unit/`,
Akzeptanztests je Anforderung in `tests/acceptance/test_akzeptanz.py`, Browser-Tests in `tests/ui/`.
Alle Tests laufen bei jedem Push in GitHub Actions (SQLite und PostgreSQL). Die Testfall-IDs stehen im
Testfallkatalog `docs/testing/testfaelle.md`.

Legende: ✅ umgesetzt und getestet · ⚪ Backlog (nicht umgesetzt) · Issue = Ticket im Produkt-Board · PR = Pull Request der Umsetzung

## Funktionale Anforderungen

| ID | Anforderung | Stand | Code (Funktion bzw. View) | Akzeptanztest | Komponenten- und Unit-Tests (Auswahl) | UI-Test | Issue | PR |
|---|---|---|---|---|---|---|---|---|
| REQ-01 | Anmeldung mit Rollen | ✅ | `views.planner_only`, `is_planner`, Django-Login | `Req01LoginTests` | `WorkflowTests` (Zugriff), `PlannerRoleTests` | `test_employee_privacy_returns_403` | – | #1 |
| REQ-02 | Mitarbeitende anlegen (ABW-02) | ✅ | `views.employees`, `forms.EmployeeForm`, `services.save_employee` | `Req02EmployeeTests` | `EmployeeManagementTests`, `EmployeeFormTests` | – | – | #1, #30, #46 |
| REQ-03 | Schichtvorlagen anlegen | ✅ | `views.templates`, `forms.TemplateForm` | `Req03TemplateTests` | `WorkflowTests.test_template_duration_validation`, `TemplateFormTests` | `test_planner_demand_template_and_qualification` | – | #1 |
| REQ-04 | Bedarf pro Schicht, Besetzungsmix | ✅ | `views.demand`, `parse_demand`, `save_demand`, `expand_to_month` | `Req04DemandTests` | `WorkflowTests` (Bedarf, Kopieren), `ParseDemandTests`, `ExpandToMonthTests` | `test_planner_demand_template_and_qualification` | – | #1 |
| REQ-05 | Planungszeitraum mit Abgabefrist (ABW-01) | ✅ | `views.period`, `services.set_deadline`, `period_status`, `readiness` | `Req05PeriodTests` | `DeadlineTests`, `PeriodStatusTests` | `test_open_submissions_require_confirmation_before_generating` | – | #1, #29 |
| REQ-06 | Verfügbarkeit mit Priorität 1–3 | ✅ | `views.availability`, `parse_priorities` | `Req06AvailabilityTests` | `WorkflowTests`, `ParsePrioritiesTests` | `test_mobile_save_submit_then_generate_month` | – | #1 |
| REQ-07 | Entwurf und Abgabe, Sperre nach Frist | ✅ | `views.availability`, `services.input_open` | `Req07ChangeAvailabilityTests` | `WorkflowTests.test_draft_then_submit…`, `DeadlineTests.test_ak3_input_locked…` | `test_change_week_warns_about_unsaved_data` | – | #1, #29 |
| REQ-08 | Plan automatisch erzeugen (P1 vor P2 vor P3, deterministisch) | ✅ | `services.generate_plan`, `match_positions`, `is_eligible` | `Req08GenerationTests` | `EngineTests`, `MatchingTests`, `FlowNetworkTests` | `test_mobile_save_submit_then_generate_month` | – | #1, #31 |
| REQ-09 | Unbesetzte Schichten anzeigen (inkl. K7, DEF-06) | ✅ | `views.unfilled`, `plan_context`, `autofill.fill_slot` | `Req09UnfilledTests`, `OneUnfilledPositionTests`, `test_unfilled_tile_links_to_all_weeks_before_plan_table` | `EngineTests.test_qualification_and_unfilled…`, `CellSummaryTests`, `CountTextTests` | `test_auto_fill_button_preserves_existing_plan` | #89, #90 | #1, #41, #104 |
| REQ-10 | Plan ansehen (AK 3 zur Abschlussversion an REQ-11 angepasst) | ✅ | `views.plan`, `plan_context` | `Req10PlanViewTests` | `WorkflowTests.test_full_workflow…`, `WeekNavigationTests` | `test_week_controls_match_height_and_navigate` | – | #1, #76 |
| REQ-11 | Plan manuell korrigieren (inkl. E-01, UC-06) | ✅ | `views.correct_assignment`, `corrections.correct_plan`, `autofill` | `Req11CorrectionTests` | `ManualCorrectionTests`, `CorrectionChangesTests`, `CorrectionMessagesTests`, `CorrectionStateTests` | `test_planner_can_remove_position_after_preview` | #2 | #41, #42 (DEF-01) |
| REQ-12 | → überführt in RB-01 | – | – | – | – | – | – | – |
| REQ-13 | Vertragsstunden und Minijob-Grenze | ⚪ Backlog (geplant Sprint 2, nicht begonnen) | Daten vorhanden (`Employee.weekly_hours`) | – | – | – | #4 | – |
| REQ-14 | Urlaub berücksichtigen | ✅ | `views.availability_overview`, `is_eligible` | `Req14VacationTests` | `EngineTests.test_vacation_overrides…`, `VacationFormTests` | – | – | #1 |
| REQ-15 | Plan veröffentlichen und einsehen (UC-07) | ✅ | `publications.publish_plan`, `views.publish`, `views.employee_plan` | `Req15PublicationTests` | `PublicationTests`, `PublicationLeadTimeTests`, `PublishedTimetableTests` | `test_publish_plan_and_switch_employee_visibility` | #6 | #41, #66 (DEF-02) |
| REQ-16 | Fairness-Historie | ⚪ Backlog | – | – | – | – | #7 | – |
| REQ-17 | KI-Erklärung | ⚪ Backlog | – | – | – | – | #8 | – |
| REQ-18 | Genehmigung | ⚪ Backlog | – | – | – | – | #9 | – |
| REQ-19 | Schichttausch | ⚪ Backlog | – | – | – | – | #10 | – |
| REQ-20 | Krankmeldung | ⚪ Backlog | – | – | – | – | #11 | – |
| REQ-21 | Vorschläge für unbesetzte Schichten | ⚪ Backlog | – | – | – | – | #14 | – |
| REQ-22 | Öffnungstage je Monat | ✅ | `views.opening`, `services.open_days`, `month_slots`, `set_opening` | `Req22OpeningDayTests` | `OpeningDayTests` | – | – | #32 |
| REQ-23 | Wochenmuster für Verfügbarkeiten | ⚪ Backlog (geplant Sprint 2, nicht begonnen) | – | – | – | – | #13 | – |
| REQ-24 | Erinnerung vor Abgabefrist | ⚪ Backlog (geplant Sprint 3, nicht begonnen) | – | – | – | – | #33 | – |
| REQ-25 | Benachrichtigung bei Planänderungen | ⚪ Backlog | – | – | – | – | #34 | – |
| REQ-26 | Kalenderexport (neu, FB-21, FB-25) | ⚪ Backlog | – | – | – | – | #53 | – |

**Umgesetzt vor P7 (E-05):** DEF-05 Monatsauswahl in Safari (#88) mit PR #101 (`views.month_navigation`;
Unit `MonthNavigationTests`, Akzeptanz `MonthSelectionTests`, UI `test_month_selection_and_navigation`),
DEF-06 „1 Positionen“ (#89) und K7 Kachel „Unbesetzt“ führt zur Liste (#90) mit PR #104
(`CountTextTests`, `OneUnfilledPositionTests`, `test_unfilled_tile_links_to_all_weeks_before_plan_table`).

**Nicht umgesetzt:** REQ-13, REQ-23 und REQ-24 waren für Sprint 2 bzw. 3 geplant und wurden zugunsten von
Qualität und Nutzertests zurückgestellt (Anforderungsdokument, Abschnitt 6; Management-Bericht).

## Qualitätsanforderungen

| ID | Zielwert | Stand | Nachweis |
|---|---|---|---|
| QR-01 | Plan ≤ 10 s für 30 MA × 3 Vorlagen × 30 Tage | ✅ erfüllt | `Qr01PerformanceTests`, `EngineTests.test_30_employees…` (TC-K-38, TC-A-QR01-1) |
| QR-02 | Mobile Nutzung ab 360 px | ✅ erfüllt | UI `test_mobile_360_and_keyboard_login`, `test_mobile_save_submit…`; Nutzertest M1 auf dem iPhone |
| QR-03 | Zugriffsschutz (HTTP 403/404, auch fremder Betrieb) | ✅ erfüllt | `Qr03Qr04PrivacyTests`, `WorkflowTests`, `CompanyIsolationTests`, UI `test_employee_privacy_returns_403` |
| QR-04 | Keine Pflichtgründe für Sperrzeiten | ✅ erfüllt | `Qr03Qr04PrivacyTests`; Datenmodell ohne Begründungsfeld |
| QR-05 | 10 Slots in ≤ 5 min | ❌ nicht erfüllt | Nutzertest P5: 2 von 3, P6: 1 von 3 (`docs/testing/nutzertests/ergebnisse_p6.md`); Ursache DEF-05 mit #101 behoben, Neumessung steht aus |
| QR-06 | Monatsplan in ≤ 30 min | ◐ teilweise | Nutzertest P5: 1 von 3, P6: 2 von 3 (`ergebnisse_p6.md`) |
| QR-07 | UI-Tests in GitHub Actions | ✅ erfüllt | Workflow `tests.yml`, Browser-Tests in `tests/ui/` |

## Rahmenbedingungen

| ID | Stand | Code | Tests | PR |
|---|---|---|---|---|
| RB-01 ArbZG | ✅ | `rules.py` (`violations`, `is_allowed`), `services.is_eligible`, `corrections` | `ArbZGRuleTests`, `ArbZGPlanningTests`, `ViolationTests`, `RestPeriodTests` | #31, #41 |
| RB-02 DSGVO | ✅ | Zugriffsschutz, Datenminimierung | wie QR-03, QR-04 | #1, #46 |
| RB-03 Feiertage SH | ✅ | `rules.holidays`, Template-Filter `holiday`, `expand_to_month` | `ArbZGRuleTests.test_holidays…`, `HolidayCalendarTests` | #31 |
| RB-04 Betriebsrat | Grundsatz | Produktgrundsätze, REQ-11, REQ-17 | – | – |

## Abweichungen (Anforderungsdokument, Abschnitt 12)

| ID | Stand |
|---|---|
| ABW-01 Abgabefrist | **geschlossen** mit PR #29, von beiden Planern bestätigt (FB-12, FB-14) |
| ABW-02 Mitarbeitende anlegen | **geschlossen** mit PR #30, von beiden Planern bestätigt (FB-12, FB-14) |
| ABW-03 Mehrere Betriebe | **geschlossen** mit PR #46: getrennte Testunternehmen mit eigenen Planungskonten, fremde Daten abgewiesen (`CompanyIsolationTests`, TC-K-88, TC-K-89) |

## Bewusste Grenzen

Ein Betrieb pro Konto; keine öffentliche Registrierung oder Unternehmenswechsel im Konto. Nachtschichten über
Mitternacht nicht enthalten (REQ-03); der Ausgleichszeitraum nach § 3 Satz 2 ArbZG wird nicht nachgehalten
(siehe `docs/design/architektur.md`). Die Abnahme durch reale Nutzerinnen und Nutzer erfolgte in zwei
aufgabenbasierten Nutzertests (Anforderungsdokument, Abschnitt 11).
