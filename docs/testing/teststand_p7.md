# Testbericht P7 – Abschluss

Verantwortlich: Anil Duth (Qualitätssicherung) · Stand: 15.12.2026 · Grundlage: `testkonzept.md`, `testfaelle.md` (v1.5), `review_richtlinie.md`, `review_ergebnisse_p7.md`, `teststand_p6.md`

Dieser Bericht ist der abschließende Testbericht für die Projektabgabe. Er fasst den Teststand nach dem Code-Freeze zusammen, dokumentiert die Behebung der im Nutzertest P6 gefundenen Defekte und bewertet den Stand gegen die Endekriterien des Testkonzepts. Alle Zahlen stammen aus dem zitierten CI-Lauf, einer lokalen Gegenprobe mit demselben Code oder den verlinkten Dokumenten.

## 1 Testobjekt und Testlauf

| Feld | Wert |
|---|---|
| Testobjekt | `main` nach dem Code-Freeze: alle Änderungen an Anwendung und Tests bis PR #106 (Merge 14.12.2026); danach nur noch Dokumentation und `tools/` |
| CI-Lauf | GitHub Actions, Lauf Nr. 219 (ID 49572761881) vom 15.12.2026, 16:12 Uhr, Commit `08d126e` – **erfolgreich** (beide Jobs) |
| Jobs | `test`: Ruff (Format und Regeln), Django-Checks, Migrationsprüfung, Unit-Tests als eigener Schritt, Backend mit SQLite inkl. Abdeckung, Browser mit Chromium · `Backend mit PostgreSQL` (PostgreSQL 18) |
| Lokale Gegenprobe | 15.12.2026, Commit `059d598` (aktueller Stand von `main`, Python 3.13): Ruff ohne Befund, `check` und Migrationsprüfung ohne Befund, 298 Backendtests OK, Abdeckung 97 % |
| Online-Demo | https://shiftplanner-demo-93eu.onrender.com (Render, Datenbank Supabase PostgreSQL seit PR #105) |

Der Lauf Nr. 220 zum letzten Commit `059d598` (Projektstatistik) wurde am 15.12. während der Installation von Chromium abgebrochen, bevor ein Test lief; er wurde neu gestartet. Der Commit ändert weder Anwendung noch Tests.

## 2 Ergebnisse je Teststufe

| Stufe | Testfälle | bestanden | fehlgeschlagen | Änderung seit P6 |
|---|---|---|---|---|
| Unit (TC-U) | **128** | 128 | 0 | +3 (PR #101) |
| Komponente (TC-K) | 118 | 118 | 0 | ±0 |
| Akzeptanz automatisiert (TC-A) | 52 | 52 | 0 | +4 (PR #101, #104) |
| **Backend gesamt** | **298** | **298** | **0** | +7 |
| Oberfläche (TC-UI) | 15 | 15 | 0 | +2 (PR #101, #104) |
| **Automatisiert gesamt** | **313** | **313** | **0** | P6: 304 |
| Akzeptanz mit Nutzenden (TC-M) | 5 Aufgaben + Praxistest | P6: 15 von 15 gelöst | 0 | kein neuer Durchgang (Abschnitt 5) |

Die 298 Backendtests verteilen sich auf `apps/planning/tests.py` (110, davon 6 Unit-Tests), `apps/planning/test_companies.py` (14), `tests/unit/` (122) und `tests/acceptance/` (52). Die Testpyramide hat die geforderte Form: 128 Unit- vor 118 Komponenten-, 52 Akzeptanz- und 15 Oberflächentests. Alle 43 Akzeptanzkriterien der umgesetzten Anforderungen sowie die 9 Akzeptanztests zu den Konsequenzen K2, K3, K7 und den Defekten DEF-05 und DEF-06 sind bestanden.

**Entwicklung über das Projekt:**

| Präsentation | Unit | Komponente | Akzeptanz | Oberfläche | gesamt | Abdeckung (Anw. / Zweige) |
|---|---|---|---|---|---|---|
| P4 (11.11.) | – | 49 (nicht nach Stufen getrennt) | – | 4 | 53 | nicht gemessen |
| P5 (25.11.) | 20 | 113 | 43 | 10 | 186 | 97,3 % / 93,3 % |
| P6 (09.12., entfallen) | 125 | 118 | 48 | 13 | 304 | 97,7 % / 93,8 % |
| **P7 (16.12.)** | **128** | **118** | **52** | **15** | **313** | **97,7 % / 93,8 %** |

**Nichtfunktionale Messwerte:** QR-01 (Planerzeugung für 30 Personen × 3 Vorlagen × 30 Tage in ≤ 10 s): Der Test TC-A-QR01-1, der fünf Erzeugungen einschließlich Testdaten ausführt, dauerte in fünf Wiederholungen am 15.12.2026 zwischen 0,55 und 0,85 s insgesamt (P5: Mittel 0,28 s je Erzeugung); die Anforderung ist mit großem Abstand erfüllt. QR-02 (360 px ohne horizontales Scrollen) ist in TC-UI-02, -06, -07, -09, -14 und -15 bestanden, QR-03 (HTTP 403 bzw. 404 bei fremden Daten) in TC-UI-08, TC-UI-09, den Komponententests zur Betriebstrennung und TC-A-QR03-1 bis -3.

## 3 Abdeckung (strukturbasierter Test)

| Messgröße (`coverage.py`, App `apps`, ohne Migrationen und Testdateien) | P6 (03.12.) | **P7 (15.12.)** |
|---|---|---|
| Anweisungsabdeckung | 97,7 % (1.349 von 1.381) | **97,7 %** (1.350 von 1.382) |
| Zweigabdeckung | 93,8 % (332 von 354) | **93,8 %** (332 von 354) |
| Kombinierter Wert (Anzeige in CI, `fail_under = 90`) | 97 % | **97 %** |

Nicht ausgeführt sind 32 Anweisungen und 22 Zweige, vor allem Fehlerpfade der Verwaltungskommandos (`seed_demo`, `prepare_usertests`, `seed_test_companies`) und je einzelne Abbruchpfade in `views.py`, `autofill.py` und `corrections.py`. Sie betreffen keine Planungsregel; die Kernmodule `services.py` (99 %) und `rules.py` (100 %) sind nahezu vollständig abgedeckt. Die Werte der lokalen Gegenprobe (1.385 Anweisungen, Python 3.13) weichen wegen der anderen Python-Version um drei Anweisungen ab; maßgeblich ist der CI-Lauf.

## 4 Defekte

| ID | Beschreibung | gefunden durch | Schwere | Status | Ticket / Nachweis |
|---|---|---|---|---|---|
| DEF-01 | Manuelle Korrektur bricht unter PostgreSQL mit HTTP 500 ab (`select_for_update()` sperrte die optionale Join-Seite) | Online-Demo (11.11.) | hoch | behoben (PR #42, 18.11.) | #63; Regressionsschutz: CI-Job „Backend mit PostgreSQL“ |
| DEF-02 | Kein Hinweis bei Veröffentlichung < 14 Tage vor Planbeginn (REQ-15 AK 1, Teil 2) | Akzeptanztest TC-A-15-1b (18.11.) | mittel | behoben (PR #66, 23.11.) | #64; TC-A-15-1b, TC-K-101 bis -103 |
| DEF-03 | UI-Test `test_mobile_360_and_keyboard_login` schlägt sporadisch fehl | CI (P4) | gering | **geschlossen** (13.12., Anil): 20 von 20 lokalen Wiederholungen bestanden; vermutete Ursache Lastspitzen der CI-Runner beim Start von Chromium, kein Fehler in Anwendung oder Test | #39 |
| DEF-04 | Startseite blockierte bei zulässigen unbesetzten Schichten (REQ-09) den Weg zum Veröffentlichen | Code-Review zu PR #82 (03.12.) | mittel | behoben (PR #84, 03.12.) | TC-A-K2-3, TC-A-K2-4 |
| DEF-05 | Monatsauswahl (`<input type="month">`) zeigt in Safari auf dem Mac keine Auswahl, nur ein Textfeld | Nutzertest P6 (NT-M3, NT-P3, 07.12.) | mittel | **behoben** (PR #101, Merge 14.12.): Auswahlliste mit „Vorheriger/Nächster Monat“, unabhängig vom Browser | #88 (geschlossen); TC-U-126 bis -128, TC-A-D5-1, TC-UI-14 |
| DEF-06 | Kachel „Unbesetzt“ zeigt „1 Positionen“ | Nutzertest P6 (Screenshots aller Planungspersonen) | gering | **behoben** (PR #104, Merge 14.12.): Singular/Plural in fünf Vorlagen | #89 (geschlossen); TC-A-D6-1, TC-A-D6-2 |

**Bug-Beschreibung am Beispiel DEF-05 (#88):** *Schritte:* In Safari auf dem Mac als Planung anmelden, „Personalbedarf“ öffnen, Monat wechseln. *Erwartet:* Auswahl eines Monats aus einer Liste (REQ-04; QR-05 setzt eine zügige Eingabe voraus). *Tatsächlich:* Safari stellt `<input type="month">` als leeres Textfeld dar; der Monat muss im Format `JJJJ-MM` getippt werden, zwei Testpersonen (NT-P3, NT-M3) war das nicht klar, bei NT-M3 kostete es etwa eine Minute. *Umgebung:* Online-Demo, Safari (macOS), 07.12.2026. *Betroffen:* REQ-04, REQ-06, QR-05. *Behebung und Regressionsschutz:* PR #101 ersetzt das Feld durch eine serverseitig erzeugte Auswahlliste; der Akzeptanztest TC-A-D5-1 schlägt fehl, sobald wieder `type="month"` im HTML steht.

Alle sechs im Projekt gefundenen Defekte sind behoben bzw. begründet geschlossen. Sie wurden auf vier verschiedenen Wegen gefunden: im Betrieb der Online-Demo (DEF-01), durch einen automatisierten Akzeptanztest (DEF-02), durch die CI (DEF-03), durch ein Code-Review (DEF-04) und durch den Nutzertest (DEF-05, DEF-06). Das bestätigt, dass die Kombination aus automatisierten Tests, Reviews und Tests mit Nutzenden nötig war: Keiner der Wege hätte alle Defekte gefunden.

## 5 Akzeptanztests mit Nutzenden

Seit P6 gab es keinen weiteren Durchgang mit Nutzenden; P6 entfiel wegen Krankheit, und die Zeit bis P7 wurde für die Behebung der P6-Befunde genutzt. Die Ergebnisse stehen vollständig in `nutzertests/ergebnisse_p5.md` und `nutzertests/ergebnisse_p6.md`; die Zusammenfassung:

| Ergebnis | P5 (20.–23.11.) | P6 (03.–07.12.) | Ziel | bewertet |
|---|---|---|---|---|
| Aufgaben ohne Hilfe gelöst (P1–P3, M1) | 12 von 12 | 12 von 12 | alle | erfüllt |
| QR-05: 10 Verfügbarkeiten in ≤ 5 min | 2 von 3 | 1 von 3 (10 / 5 / 10 min) | alle | **nicht erfüllt** |
| QR-06: Monatsplanung P1–P3 in ≤ 30 min | 1 von 3 (40 / 65 / 25 min) | 2 von 3 (19 / 30 / 35 min) | alle | teilweise, verbessert |
| Schwierigkeit je Aufgabe (SEQ, Median) | 5 | 6 | ≥ 5 | erfüllt |
| UMUX-LITE „erfüllt Anforderungen“ / „einfach“ | 5,3 / 5,5 | 6,7 / 6,2 | ≥ 5 | erfüllt |
| Praxistest K6: Plan so veröffentlichen? | – | 1 × ja, 2 × mit kleinen Änderungen | dokumentiert | erfüllt |

DEF-05 ist die einzige eindeutig belegte Ursache für das Verfehlen von QR-05: Bei NT-M3 kostete die Monatsauswahl in Safari etwa eine Minute. Bei NT-M1 lag die Überschreitung daran, dass die Person eigene Wünsche statt der Vorgabe abgewogen hat; außerdem schließt die Messung Anmeldung, Monatswahl und den langsamen Start der kostenlosen Demo ein. Ob die Behebung QR-05 tatsächlich erfüllt, ist **nicht gemessen**; das ist die wichtigste offene Prüfung nach Projektende (Abschnitt 8).

## 6 Statische Prüfungen

| Prüfung | Ergebnis | Nachweis |
|---|---|---|
| Statische Analyse (Ruff, Format und Regeln) | ohne Befund in jedem CI-Lauf seit P4; lokal am 15.12. „77 files already formatted“, „All checks passed!“ | `CONTRIBUTING.md`, Abschnitt 4; `pyproject.toml` |
| Code-Reviews seit P6 (#85 bis #110) | 11 von 11 in `main` gemergten PRs von einer anderen Person freigegeben, 9 davon mit begründetem Kommentar nach Vorlage; 6 zusätzliche Reviews von Bennet mit 6 Befunden, davon 4 behoben bzw. in Behebung, 2 offen | `review_ergebnisse_p7.md` |
| Inspektion Entwurfsdokumente | P5: 16 Befunde, alle behoben (#60, #71); P7: Konsistenz Diagramme ↔ Code geprüft (PR #107/#108; Befund zur Beschriftung vor dem Merge behoben, 7bc02f3) | `review_ergebnisse_p5.md`, `review_ergebnisse_p7.md` |

## 7 Bewertung gegen die Endekriterien (Testkonzept, Abschnitt 7)

| Endekriterium | Stand P7 | erfüllt? |
|---|---|---|
| Alle Testfälle des Katalogs ausgeführt und dokumentiert | 313 automatisiert ausgeführt (Lauf Nr. 219); TC-M-01 bis TC-M-05 und K6 in P5/P6 mit Nutzenden ausgeführt | **ja** |
| Alle Akzeptanzkriterien der umgesetzten Anforderungen bestanden | 43 von 43 sowie 9 von 9 zu K2, K3, K7, DEF-05, DEF-06 | **ja** |
| Zweigabdeckung `planning` ≥ 90 % | 93,8 % | **ja** |
| Kein offener Fehler „kritisch“ oder „hoch“ | keine offenen Defekte | **ja** |
| Verbleibende Fehler mit Begründung dokumentiert | keine verbleibenden Defekte; offene Qualitätsziele in Abschnitt 8 | **ja** |

## 8 Qualitätsdiskussion

**Was die Tests belegen.** Die fachlich kritischen Regeln – Prioritätsreihenfolge, keine Überschneidungen, Urlaub, Qualifikationen, Arbeitszeitgesetz und Feiertage – sind auf Unit- und Komponentenebene mit Grenzwerten und Entscheidungstabellen geprüft und laufen bei jedem Push auf zwei Datenbanken. Jedes Akzeptanzkriterium hat einen eigenen Test im Format Gegeben/Wenn/Dann. Jeder behobene Defekt hat einen Regressionstest, der vor der Korrektur fehlschlug (DEF-02) bzw. den Fehler nachstellt (DEF-01, DEF-04 bis DEF-06).

**Was die Tests nicht belegen.** Die Bedienzeiten (QR-05, QR-06) lassen sich nur mit Nutzenden messen. Hier ist ShiftPlanner noch nicht am Ziel: QR-05 wurde in P6 nur in einem von drei Fällen erreicht, QR-06 in zwei von drei. Die Zahl der Testpersonen (sechs aus drei Betrieben) reicht nach Nielsen und Landauer (1993) aus, um die häufigsten Bedienprobleme zu finden, aber nicht für belastbare Aussagen über Zeiten. Hinzu kommen dokumentierte Einschränkungen des P6-Durchgangs (ein Screenshot mit fremdem Konto, ein fehlender Screenshot, Zeiten aus Selbstangaben).

**Was wir anders machen würden.** Erstens hätten wir Tests mit Nutzenden früher und mit festem Protokoll begonnen; der erste Durchgang (P5) war in Aufgabe M2 nicht auswertbar, weil Antworten aus der Erinnerung gegeben wurden. Zweitens hätten die Unit-Tests von Anfang an die Basis bilden sollen, statt sie nach dem Feedback zu P5 nachzuziehen. Drittens sind die Reviews zwar seit der Richtlinie begründet, finden aber weiterhin nicht an der Codezeile statt (0 Inline-Kommentare), und die Freigaben sind ungleich verteilt (`review_ergebnisse_p7.md`).

**Offene Punkte nach Projektende:** QR-05 nach der Behebung von DEF-05 mit Nutzenden erneut messen; den Befund aus dem Review zu #107 (veraltete Datenbank-Deklaration in `render.yaml`) beheben, der bewusst nicht mehr in den Abgabestand übernommen wurde (PR #113); der Befund zu #108 ist behoben; die Backlog-Punkte K8–K10 bei Umsetzung mit Tests absichern.

**Gesamtbewertung:** Alle 313 automatisierten Tests sind auf beiden Datenbanken und im Browser grün, die Abdeckung liegt bei 97,7 % der Anweisungen und 93,8 % der Zweige, alle Endekriterien des Testkonzepts sind erfüllt, und alle sechs gefundenen Defekte sind behoben bzw. begründet geschlossen. Funktional ist ShiftPlanner damit gut abgesichert; bei der Bediengeschwindigkeit (QR-05, teilweise QR-06) ist das Ziel noch nicht nachweislich erreicht.

## Literatur

- Cohn, M. (2009): *Succeeding with Agile: Software Development Using Scrum*. Addison-Wesley.
- ISTQB (2023): *Certified Tester Foundation Level Syllabus*, Version 4.0.
- Nielsen, J.; Landauer, T. K. (1993): A mathematical model of the finding of usability problems. In: *Proc. INTERACT/CHI '93*, S. 206–213.
